"""
Gundam Assemble — Swiss-Minimalist Editorial Poster Motion Pilot ($0 Local)
===========================================================================
Inspired by `@miraclestudios_` (`7640008162271038740`):
  - Dual-polarity hard cuts: Light studio paper gray <-> Pure void black #000000
  - Strict 3-color editorial palette: Gray/White + Black + Crimson Red #C8231B
    (Unicorn's authentic Psycho-Frame color pops on Reveal beats B04 & B06)
  - 1px CAD wireframes, micro-copy print texture, rotating asterisk (*), barcode
  - Two-tier weight Thai typography (`Prompt SemiBold` + `Kanit ExtraBold`)
  - 2.5D horizontal parallax background display words (`RESPONSE`, `BEAM MAGNUM`,
    `RX-0 UNICORN`, `DESTROY MODE`)
  - One-way forward motion only (ZERO ping-pong) + clean standalone sub-MP4 concat

STRICT COMPLIANCE:
  - ZERO Pillow `draw.text()` / `ImageDraw` — 100% HarfBuzz/Chromium (Edge headless)
    + FFmpeg 30 fps H.264 compositing.
  - All readable Thai text & key specs strictly inside X: 70-880 px, Y: 310-1250 px.
  - Unicorn white armor protected via `remove_interior_holes=False` + localized
    pure-white peg-gap cleanup only.
"""

from __future__ import annotations

import argparse
import base64
import json
import shutil
import subprocess
import sys
import tempfile
from collections import deque
from pathlib import Path
from typing import Any

import imageio_ffmpeg
import numpy as np
from PIL import Image

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR / "scripts"))
import extract_miniature_cutouts as emc  # noqa: E402
import generate_stat_hud_charts as g  # noqa: E402

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
FPS = 30
W, H = 1080, 1920

# Strict 3-color Swiss-Minimalist palette
RED = "#C8231B"
RED_DARK = "#9E1B14"
BLACK = "#000000"
INK = "#111111"
PAPER_HI = "#EFEFEF"
PAPER_MID = "#D6D6D6"
PAPER_LO = "#BDBDBD"
SILVER = "#D4D4D8"

REF_IMG = ROOT_DIR / "assets" / "miniature-references" / "EX01" / "EX01-U01-unicorn-gundam-destroy-mode.jpg"
CUTOUT_DIR = ROOT_DIR / "assets" / "miniature-references" / "cutouts"
OUT_COLOR = CUTOUT_DIR / "EX01-U01-unicorn-color.png"
OUT_BW = CUTOUT_DIR / "EX01-U01-unicorn-bw.png"
OUT_RIM = CUTOUT_DIR / "EX01-U01-unicorn-rim.png"
OUT_CUTOUT_QA = CUTOUT_DIR / "qa_unicorn_editorial.png"

AUDIO_DIR = ROOT_DIR / "assets" / "audio" / "pilot_unicorn_paxa_scenes"
TIMINGS_PATH = AUDIO_DIR / "vo_timings.json"
BGM_PATH = ROOT_DIR / "assets" / "audio" / "ep02_scenes" / "invideo_ready" / "ep02_lofi_bgm.wav"
SFX_IMPACT = ROOT_DIR / "assets" / "audio" / "ep02_v2_scenes" / "invideo_ready" / "sfx_impact.wav"
SFX_WHOOSH = ROOT_DIR / "assets" / "audio" / "ep02_v2_scenes" / "invideo_ready" / "sfx_whoosh.wav"
SFX_POP = ROOT_DIR / "assets" / "audio" / "ep02_v2_scenes" / "invideo_ready" / "sfx_pop.wav"

PILOT_DIR = ROOT_DIR / "canva" / "Gundam Assemble" / "PILOT-Editorial"
QA_DIR = PILOT_DIR / "qa"
OUT_MP4 = PILOT_DIR / "PILOT-Editorial-Unicorn.mp4"

BEAT_PAD = 0.14  # rhythmic breath between VO beats


def configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def run_ffmpeg(args: list[str]) -> None:
    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error", *args]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{' '.join(cmd)}\n{res.stderr}")


def load_data_uri(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


# ---------------------------------------------------------------------------
# Step 1: Unicorn Cutout Extraction & Visual QA (White-Armor Safe!)
# ---------------------------------------------------------------------------
def clean_localized_peg_gap(cutout: Image.Image) -> tuple[Image.Image, int]:
    """Remove enclosed pure-white gap(s) strictly in the lower-right peg/base triangle."""
    arr = np.array(cutout, dtype=np.uint8)
    h, w, _ = arr.shape
    rgb = arr[..., :3]
    alpha = arr[..., 3]
    min_c = rgb.min(axis=2)
    max_c = rgb.max(axis=2)
    is_pure_white = (min_c >= 245) & ((max_c - min_c) <= 8) & (alpha > 200)

    # Search strictly below 72% height and right of 60% width (heel peg <-> shin <-> black base)
    # Also find any pure-white island completely enclosed near the base (y > 0.72*h)
    y0, y1 = int(h * 0.70), int(h * 0.94)
    x0, x1 = int(w * 0.56), int(w * 0.92)

    visited = np.zeros((h, w), dtype=bool)
    removed = 0
    for sy in range(y0, y1):
        for sx in range(x0, x1):
            if not is_pure_white[sy, sx] or visited[sy, sx]:
                continue
            # BFS connected component inside strict bottom-right ROI
            comp: list[tuple[int, int]] = []
            q: deque[tuple[int, int]] = deque([(sy, sx)])
            visited[sy, sx] = True
            touches_roi_top = False
            while q:
                cy, cx = q.popleft()
                comp.append((cy, cx))
                if cy <= y0 + 2:
                    touches_roi_top = True
                for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                    if y0 <= ny < y1 and x0 <= nx < x1 and not visited[ny, nx] and is_pure_white[ny, nx]:
                        visited[ny, nx] = True
                        q.append((ny, nx))
            # Remove only enclosed gap pockets (not reaching upper leg armor)
            if not touches_roi_top and len(comp) >= 250:
                for cy, cx in comp:
                    arr[cy, cx, 3] = 0
                    removed += 1

    # 1px gentle de-fringe around newly cleared peg-gap pixels
    if removed > 0:
        is_trans = arr[..., 3] == 0
        dil = np.zeros_like(is_trans)
        dil[1:, :] |= is_trans[:-1, :]
        dil[:-1, :] |= is_trans[1:, :]
        dil[:, 1:] |= is_trans[:, :-1]
        dil[:, :-1] |= is_trans[:, 1:]
        edge = (~is_trans) & dil
        edge_min = rgb.min(axis=2)
        edge_ch = rgb.max(axis=2) - edge_min
        fringe = edge & (edge_min > 205) & (edge_ch < 22)
        arr[fringe, 3] = np.clip((248.0 - edge_min[fringe]) / 43.0 * 255.0, 28, 255).astype(np.uint8)
        arr[fringe, :3] = np.clip(arr[fringe, :3].astype(np.float32) * 0.62, 0, 255).astype(np.uint8)

    return Image.fromarray(arr, mode="RGBA"), removed


def make_editorial_bw(cutout: Image.Image, mode: str) -> Image.Image:
    """Create high-contrast Swiss editorial B&W (`bw`) or dark-mode rim (`rim`) cutout."""
    arr = np.array(cutout, dtype=np.float32)
    r, g_ch, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    # Weight red slightly darker so crimson Psycho-Frame reads as rich graphic contrast in B&W
    lum = (0.24 * r + 0.60 * g_ch + 0.16 * b) / 255.0
    if mode == "bw":
        # Strong editorial S-curve for light paper gray posters
        x = np.clip((lum - 0.50) * 1.48 + 0.48, 0.0, 1.0)
        x = x * x * (3.0 - 2.0 * x)
        v = np.clip(x * 252.0, 6.0, 252.0)
        out = np.stack([v, v, v, a], axis=-1)
    elif mode == "rim":
        # Moody dark-mode monochrome: deep shadows + sharp silver highlights
        x = np.clip((lum - 0.46) * 1.68 + 0.40, 0.0, 1.0)
        x = np.power(x, 1.18)
        v = np.clip(x * 246.0 + 4.0, 4.0, 250.0)
        out = np.stack([v * 0.99, v * 0.99, v * 1.01, a], axis=-1)
    else:
        raise ValueError(f"Unknown mode: {mode}")
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), mode="RGBA")


def extract_unicorn_cutouts() -> None:
    CUTOUT_DIR.mkdir(parents=True, exist_ok=True)
    src = Image.open(REF_IMG)
    sw, sh = src.size
    print(f"Source Unicorn photo: {sw}x{sh}")

    # Scale watermark boxes proportionally to source resolution (original Bandai 2000x2000)
    tl_w = int(sw * 0.36)
    tl_h = int(sh * 0.048)
    bl_w = int(sw * 0.32)
    bl_h = int(sh * 0.045)

    # CRITICAL: remove_interior_holes=False protects Unicorn's white armor panels!
    color = emc.remove_white_bg_bfs(
        src,
        bg_min_rgb=241,
        bg_max_chroma=14,
        clear_top_left_wm=(tl_w, tl_h),
        clear_bot_left_wm=(bl_w, bl_h),
        pad=10,
        remove_interior_holes=False,
    )
    color, peg_removed = clean_localized_peg_gap(color)
    print(f"Peg-gap pure-white pixels cleaned: {peg_removed:,}")

    # Downscale cleanly if huge so Chromium data URIs & FFmpeg stay snappy
    if color.width > 1200 or color.height > 1200:
        scale = 1200.0 / max(color.width, color.height)
        color = color.resize(
            (int(color.width * scale), int(color.height * scale)),
            Image.Resampling.LANCZOS,
        )

    bw = make_editorial_bw(color, mode="bw")
    rim = make_editorial_bw(color, mode="rim")

    color.save(OUT_COLOR)
    bw.save(OUT_BW)
    rim.save(OUT_RIM)
    print(f"Saved {OUT_COLOR.relative_to(ROOT_DIR)} ({color.width}x{color.height})")
    print(f"Saved {OUT_BW.relative_to(ROOT_DIR)} ({bw.width}x{bw.height})")
    print(f"Saved {OUT_RIM.relative_to(ROOT_DIR)} ({rim.width}x{rim.height})")

    # Build 3x2 visual QA sheet on both #DCDCDC light gray and #000000 pure black
    cell_w, cell_h = 540, 540
    sheet = Image.new("RGBA", (cell_w * 3, cell_h * 2), (220, 220, 220, 255))
    black_row = Image.new("RGBA", (cell_w * 3, cell_h), (0, 0, 0, 255))
    sheet.alpha_composite(black_row, (0, cell_h))

    for idx, img in enumerate((color, bw, rim)):
        emc.paste_fit(sheet, img, (idx * cell_w + 20, 20, cell_w - 40, cell_h - 40))
        emc.paste_fit(sheet, img, (idx * cell_w + 20, cell_h + 20, cell_w - 40, cell_h - 40))

    sheet.convert("RGB").save(OUT_CUTOUT_QA, quality=95)
    print(f"Saved Cutout QA sheet: {OUT_CUTOUT_QA.relative_to(ROOT_DIR)}")


# ---------------------------------------------------------------------------
# Step 3: HarfBuzz / Edge-Headless Chromium HTML Layer Builders
# ---------------------------------------------------------------------------
def base_css_extra() -> str:
    return f"""
    .micro {{
      font-family: 'PromptSB', sans-serif;
      font-size: 16px;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      line-height: 1.35;
    }}
    .tier-top {{
      font-family: 'PromptSB', sans-serif;
      font-size: 46px;
      line-height: 1.24;
      letter-spacing: -0.015em;
    }}
    .tier-bot {{
      font-family: 'KanitEB', sans-serif;
      font-size: 88px;
      line-height: 1.06;
      letter-spacing: -0.025em;
    }}
    .paper-bg {{
      position: absolute; inset: 0;
      background:
        radial-gradient(circle at 50% 42%, {PAPER_HI} 0%, {PAPER_MID} 56%, {PAPER_LO} 100%);
    }}
    .paper-vignette {{
      position: absolute; inset: 0;
      background:
        linear-gradient(90deg, rgba(0,0,0,0.20) 0%, rgba(0,0,0,0.0) 14%, rgba(0,0,0,0.0) 86%, rgba(0,0,0,0.20) 100%),
        linear-gradient(180deg, rgba(0,0,0,0.14) 0%, rgba(0,0,0,0.0) 12%, rgba(0,0,0,0.0) 88%, rgba(0,0,0,0.18) 100%);
    }}
    .grain {{
      position: absolute; inset: 0; opacity: 0.045;
      background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='180' height='180' filter='url(%23n)' opacity='1'/%3E%3C/svg%3E");
    }}
    .void-bg {{
      position: absolute; inset: 0;
      background: {BLACK};
    }}
    """


def barcode_svg(color: str = "#111111", width: int = 280, height: int = 44) -> str:
    bars = [2, 1, 3, 1, 1, 2, 4, 1, 2, 2, 1, 3, 1, 1, 2, 3, 2, 1, 1, 4, 1, 2, 1, 3, 1, 2, 2, 1, 3, 1, 2]
    x = 0
    rects = []
    for i, bw in enumerate(bars):
        px = bw * 3
        if i % 2 == 0:
            rects.append(f'<rect x="{x}" y="0" width="{px}" height="{height}" fill="{color}"/>')
        x += px + 2
    return f'<svg width="{width}" height="{height}" viewBox="0 0 {x} {height}" xmlns="http://www.w3.org/2000/svg">{"".join(rects)}</svg>'


def asterisk_svg(color: str, size: int = 120) -> str:
    return f"""<svg width="{size}" height="{size}" viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
      <g transform="translate(60,60)" stroke="{color}" stroke-width="18" stroke-linecap="butt">
        <line x1="0" y1="-48" x2="0" y2="48"/>
        <line x1="-41.5" y1="-24" x2="41.5" y2="24"/>
        <line x1="41.5" y1="-24" x2="-41.5" y2="24"/>
      </g>
    </svg>"""


def render_page(browser: Path, body: str, out_path: Path, width: int = W, height: int = H, transparent: bool = False) -> None:
    html = g.base_page_shell(
        width=width,
        height=height,
        body_html=body,
        extra_css=base_css_extra(),
        transparent=transparent,
    )
    g.render_html_to_png(browser, html, out_path, width=width, height=height, transparent=transparent)


def render_assets(browser: Path, work: Path) -> dict[str, Path]:
    """Render all HarfBuzz/Chromium RGBA layers for B01-B06."""
    a: dict[str, Path] = {}

    # Shared rotating asterisk PNGs (render at 560x560 first — avoids Windows Edge min window-size crop!)
    star_blk_big = work / "star_blk_big.png"
    render_page(browser, f'<div style="display:flex;align-items:center;justify-content:center;width:560px;height:560px;">{asterisk_svg(INK, 480)}</div>', star_blk_big, 560, 560, True)
    a["star_blk"] = work / "star_blk.png"
    Image.open(star_blk_big).convert("RGBA").resize((120, 120), Image.Resampling.LANCZOS).save(a["star_blk"])

    star_wht_big = work / "star_wht_big.png"
    render_page(browser, f'<div style="display:flex;align-items:center;justify-content:center;width:560px;height:560px;">{asterisk_svg("#FFFFFF", 480)}</div>', star_wht_big, 560, 560, True)
    a["star_wht"] = work / "star_wht.png"
    Image.open(star_wht_big).convert("RGBA").resize((120, 120), Image.Resampling.LANCZOS).save(a["star_wht"])

    # ---------------- B01: LIGHT Polarity Hook ----------------
    a["b01_bg"] = work / "b01_bg.png"
    render_page(browser, f"""
      <div class="paper-bg"></div><div class="grain"></div><div class="paper-vignette"></div>
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <line x1="68" y1="215" x2="68" y2="1780" stroke="rgba(0,0,0,0.22)" stroke-width="1"/>
        <line x1="888" y1="215" x2="888" y2="1780" stroke="rgba(0,0,0,0.16)" stroke-width="1"/>
        <line x1="68" y1="215" x2="888" y2="215" stroke="rgba(0,0,0,0.24)" stroke-width="1"/>
        <line x1="68" y1="1780" x2="888" y2="1780" stroke="rgba(0,0,0,0.24)" stroke-width="1"/>
        <circle cx="965" cy="1710" r="46" fill="{RED}"/>
        <circle cx="480" cy="1180" r="248" fill="{RED}"/>
      </svg>
      <div class="micro" style="position:absolute;left:88px;top:232px;color:#111;">
        EX01 // RX-0 · GUNDAM ASSEMBLE<br/>
        <span style="opacity:0.65;">SCALE 1/360 · 48×42MM HEX</span>
      </div>
      <div style="position:absolute;right:208px;top:230px;width:62px;height:62px;border:1.5px solid rgba(0,0,0,0.42);border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:'KanitEB';font-size:20px;color:#111;">01</div>
      <div style="position:absolute;left:180px;top:1716px;opacity:0.82;">{barcode_svg("#141414", 300, 42)}</div>
      <div class="micro" style="position:absolute;left:505px;top:1730px;color:#141414;font-size:13px;opacity:0.75;">UNIT DOSSIER · DESTROY</div>
    """, a["b01_bg"])

    a["b01_orbit"] = work / "b01_orbit.png"
    render_page(browser, f"""
      <svg width="640" height="640" viewBox="0 0 640 640" xmlns="http://www.w3.org/2000/svg">
        <circle cx="320" cy="320" r="298" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="4 18" stroke-linecap="round"/>
        <circle cx="320" cy="320" r="268" fill="none" stroke="rgba(17,17,17,0.35)" stroke-width="1.5"/>
        <circle cx="320" cy="22" r="8" fill="{RED}"/>
        <circle cx="618" cy="320" r="6" fill="#111111"/>
      </svg>
    """, a["b01_orbit"], 640, 640, True)

    a["b01_txt"] = work / "b01_txt.png"
    render_page(browser, f"""
      <div style="position:absolute;left:86px;top:352px;width:780px;">
        <div class="tier-top" style="color:{INK};">Unicorn Gundam ไม่ได้โหดเพราะ</div>
        <div style="display:flex;align-items:baseline;gap:14px;margin-top:-2px;">
          <div class="tier-bot" style="color:{INK};font-size:108px;">ยิงแรง</div>
          <div style="width:24px;height:24px;border-radius:50%;background:{RED};transform:translateY(-8px);"></div>
        </div>
        <div style="width:210px;height:7px;background:{RED};margin-top:10px;"></div>
      </div>
    """, a["b01_txt"], transparent=True)

    # ---------------- B02: LIGHT Polarity Wireframe + Red Square ----------------
    a["b02_bg"] = work / "b02_bg.png"
    render_page(browser, f"""
      <div class="paper-bg"></div><div class="grain"></div><div class="paper-vignette"></div>
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <circle cx="480" cy="220" r="460" fill="none" stroke="rgba(0,0,0,0.42)" stroke-width="1.2"/>
        <circle cx="480" cy="1760" r="520" fill="none" stroke="rgba(0,0,0,0.42)" stroke-width="1.2"/>
        <path d="M 78 650 A 402 402 0 0 1 882 650 L 882 1460 A 402 402 0 0 1 78 1460 Z" fill="none" stroke="rgba(0,0,0,0.38)" stroke-width="1.2"/>
        <rect x="248" y="750" width="464" height="464" fill="none" stroke="{RED}" stroke-width="2.5"/>
        <rect x="284" y="786" width="392" height="392" fill="{RED}"/>
        <line x1="78" y1="1460" x2="882" y2="1460" stroke="rgba(0,0,0,0.42)" stroke-width="1.2"/>
      </svg>
      <div class="micro" style="position:absolute;left:88px;top:245px;color:#111;">ARCH / UC 0096 · LONDO BELL</div>
      <div class="micro" style="position:absolute;left:180px;top:1476px;color:#111;font-size:13px;opacity:0.8;">RX-0 &nbsp;·&nbsp; DESTROY MODE &nbsp;·&nbsp; 10 VP &nbsp;·&nbsp; 14 HP &nbsp;·&nbsp; TL 3</div>
    """, a["b02_bg"])

    a["b02_ntd"] = work / "b02_ntd.png"
    render_page(browser, """
      <div style="width:1600px;height:320px;display:flex;align-items:center;gap:90px;font-family:'KanitEB';font-size:250px;letter-spacing:-0.04em;color:rgba(12,12,12,0.18);white-space:nowrap;">
        <span>NT-D</span><span>NT-D</span><span>NT-D</span>
      </div>
    """, a["b02_ntd"], 1600, 320, True)

    a["b02_txt"] = work / "b02_txt.png"
    render_page(browser, f"""
      <div style="position:absolute;left:84px;top:338px;width:780px;">
        <div class="tier-top" style="color:{INK};">แต่มันคือตัว 10 VP ที่</div>
        <div class="tier-bot" style="color:{RED};font-size:94px;margin-top:2px;">ปิดสกิลสวน</div>
        <div style="display:inline-block;margin-top:16px;padding:7px 18px;background:{INK};color:#FFFFFF;font-family:'KanitB';font-size:27px;letter-spacing:0.06em;">
          NEWTYPE DESTROYER · ONGOING
        </div>
      </div>
    """, a["b02_txt"], transparent=True)

    # ---------------- B03: DARK Polarity Void + Scrolling RESPONSE ----------------
    a["b03_bg"] = work / "b03_bg.png"
    render_page(browser, f"""
      <div class="void-bg"></div>
      <div style="position:absolute;inset:0;background:radial-gradient(circle at 46% 66%, rgba(255,255,255,0.11) 0%, rgba(0,0,0,0) 48%);"></div>
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <polyline points="770,295 878,295 878,470" fill="none" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <line x1="78" y1="1760" x2="290" y2="1760" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <circle cx="848" cy="1760" r="6" fill="{RED}"/>
      </svg>
      <div class="micro" style="position:absolute;left:420px;top:245px;color:#FFFFFF;opacity:0.85;border:1px solid rgba(255,255,255,0.35);padding:5px 14px;">DISCOVER // ABILITY 02</div>
    """, a["b03_bg"])

    a["b03_para"] = work / "b03_para.png"
    render_page(browser, """
      <div style="width:2400px;height:320px;display:flex;align-items:center;gap:110px;font-family:'KanitEB';font-size:235px;letter-spacing:-0.03em;color:rgba(255,255,255,0.13);white-space:nowrap;">
        <span>RESPONSE</span><span>RESPONSE</span><span>RESPONSE</span>
      </div>
    """, a["b03_para"], 2400, 320, True)

    a["b03_txt"] = work / "b03_txt.png"
    render_page(browser, """
      <div style="position:absolute;left:84px;top:395px;width:780px;">
        <div class="tier-top" style="color:#E5E5E5;">สกิล Newtype Destroyer</div>
        <div class="tier-bot" style="color:#FFFFFF;font-size:78px;line-height:1.22;margin-top:6px;">ศัตรูกด Response<br/>ไม่ได้เลย</div>
      </div>
    """, a["b03_txt"], transparent=True)

    a["b03_badge"] = work / "b03_badge.png"
    render_page(browser, f"""
      <div style="position:absolute;left:84px;top:698px;display:inline-flex;align-items:center;gap:12px;padding:10px 24px;background:{RED};color:#FFFFFF;font-family:'KanitEB';font-size:32px;letter-spacing:0.05em;box-shadow:0 12px 28px rgba(200,35,27,0.45);">
        <span>✕</span>
        <span style="text-decoration:line-through;text-decoration-thickness:3px;">RESPONSE</span>
        <span>LOCKED</span>
      </div>
    """, a["b03_badge"], transparent=True)

    # ---------------- B04: DARK Polarity FULL COLOR REVEAL ----------------
    a["b04_bg"] = work / "b04_bg.png"
    render_page(browser, f"""
      <div class="void-bg"></div>
      <div style="position:absolute;inset:0;background:radial-gradient(circle at 46% 68%, rgba(200,35,27,0.34) 0%, rgba(200,35,27,0.08) 32%, rgba(0,0,0,0) 60%);"></div>
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <polyline points="72,300 72,240 165,240" fill="none" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <polyline points="884,300 884,240 792,240" fill="none" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <circle cx="480" cy="1260" r="340" fill="none" stroke="rgba(200,35,27,0.28)" stroke-width="1.5" stroke-dasharray="6 14"/>
      </svg>
      <div class="micro" style="position:absolute;left:92px;top:248px;color:#FFFFFF;opacity:0.88;">PSYCHO-FRAME // <span style="color:{RED};">ACTIVE</span></div>
      <div class="micro" style="position:absolute;left:678px;top:248px;color:#FFFFFF;opacity:0.78;">RNG 4 · HEX</div>
    """, a["b04_bg"])

    a["b04_para"] = work / "b04_para.png"
    render_page(browser, """
      <div style="width:2600px;height:320px;display:flex;align-items:center;gap:120px;font-family:'KanitEB';font-size:220px;letter-spacing:-0.03em;color:rgba(255,255,255,0.12);white-space:nowrap;">
        <span>BEAM MAGNUM</span><span>BEAM MAGNUM</span>
      </div>
    """, a["b04_para"], 2600, 320, True)

    a["b04_txt"] = work / "b04_txt.png"
    render_page(browser, """
      <div style="position:absolute;left:84px;top:338px;width:780px;">
        <div class="tier-top" style="color:#E5E5E5;font-size:43px;">Beam Magnum · 4 ช่อง · 8 เต๋า</div>
        <div class="tier-bot" style="color:#FFFFFF;font-size:80px;margin-top:4px;">คริแรง + บัฟเพื่อน</div>
      </div>
    """, a["b04_txt"], transparent=True)

    a["b04_bar"] = work / "b04_bar.png"
    g_bar_cmd = [
        "-f", "lavfi", "-i", f"color=c=0x{RED.lstrip('#')}:s=560x8:d=1",
        "-frames:v", "1", "-vf", "format=rgba", str(a["b04_bar"]),
    ]
    run_ffmpeg(g_bar_cmd)

    a["b04_spec"] = work / "b04_spec.png"
    render_page(browser, f"""
      <div style="position:absolute;left:84px;top:562px;width:770px;display:flex;flex-wrap:wrap;gap:12px;">
        <div style="padding:8px 18px;border:1.5px solid rgba(255,255,255,0.45);background:rgba(15,15,18,0.86);font-family:'PromptSB';font-size:27px;color:#FFFFFF;">
          TL 4 · คริ <span style="color:{RED};">+1 ดาเมจ/Upgrade</span>
        </div>
        <div style="padding:8px 18px;border:1.5px solid rgba(200,35,27,0.8);background:rgba(200,35,27,0.22);font-family:'PromptSB';font-size:27px;color:#FFFFFF;">
          บัฟเพื่อน Rng 3
        </div>
      </div>
    """, a["b04_spec"], transparent=True)

    # ---------------- B05: LIGHT Polarity Stark Brutalist Monolith ----------------
    a["b05_bg"] = work / "b05_bg.png"
    render_page(browser, f"""
      <div class="paper-bg"></div><div class="grain"></div><div class="paper-vignette"></div>
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <line x1="78" y1="215" x2="78" y2="1800" stroke="rgba(0,0,0,0.55)" stroke-width="1.5"/>
        <line x1="882" y1="215" x2="882" y2="415" stroke="rgba(0,0,0,0.55)" stroke-width="1.5"/>
        <line x1="480" y1="215" x2="882" y2="215" stroke="rgba(0,0,0,0.55)" stroke-width="1.5"/>
        <circle cx="842" cy="242" r="5" fill="#111"/><circle cx="858" cy="242" r="5" fill="#111"/><circle cx="874" cy="242" r="5" fill="#111"/>
        <!-- Brutalist Black Monolith -->
        <rect x="260" y="1305" width="440" height="615" fill="#0A0A0A"/>
        <polygon points="260,1305 300,1270 660,1270 700,1305" fill="#C4C4C4" stroke="#111" stroke-width="1"/>
      </svg>
      <div class="micro" style="position:absolute;left:98px;top:1240px;color:#111;font-size:14px;">ARCH / EX01-U01</div>
      <div style="position:absolute;left:110px;top:1816px;width:96px;height:14px;background:#111;border-radius:7px;"></div>
    """, a["b05_bg"])

    a["b05_txt"] = work / "b05_txt.png"
    render_page(browser, f"""
      <div style="position:absolute;left:98px;top:330px;width:765px;">
        <div class="tier-top" style="color:{INK};">แต่แลกด้วยราคา</div>
        <div class="tier-bot" style="color:{INK};font-size:86px;margin-top:4px;">10 VP · Start TL 3</div>
      </div>
    """, a["b05_txt"], transparent=True)

    a["b05_pill1"] = work / "b05_pill1.png"
    render_page(browser, f"""
      <div style="position:absolute;left:98px;top:560px;padding:9px 22px;background:{RED};color:#FFFFFF;font-family:'PromptSB';font-size:29px;">
        แพงที่สุดในกล่อง EX01
      </div>
    """, a["b05_pill1"], transparent=True)

    a["b05_pill2"] = work / "b05_pill2.png"
    render_page(browser, f"""
      <div style="position:absolute;left:98px;top:636px;padding:9px 22px;background:{INK};color:#FFFFFF;font-family:'PromptSB';font-size:29px;">
        เริ่มเดินช้ากว่าเพื่อน
      </div>
    """, a["b05_pill2"], transparent=True)

    # ---------------- B06: DARK Polarity Dual-Row Parallax Climax + CTA ----------------
    a["b06_bg"] = work / "b06_bg.png"
    render_page(browser, f"""
      <div class="void-bg"></div>
      <div style="position:absolute;inset:0;background:radial-gradient(circle at 38% 66%, rgba(200,35,27,0.38) 0%, rgba(200,35,27,0.08) 34%, rgba(0,0,0,0) 62%);"></div>
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <line x1="650" y1="305" x2="880" y2="305" stroke="rgba(255,255,255,0.75)" stroke-width="2"/>
        <circle cx="848" cy="405" r="34" fill="rgba(255,255,255,0.16)" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <circle cx="848" cy="436" r="34" fill="rgba(255,255,255,0.88)"/>
      </svg>
      <div class="micro" style="position:absolute;left:735px;top:270px;color:#FFFFFF;font-size:15px;">NEXT →</div>
    """, a["b06_bg"])

    a["b06_para1"] = work / "b06_para1.png"
    render_page(browser, """
      <div style="width:2800px;height:300px;display:flex;align-items:center;gap:100px;font-family:'KanitEB';font-size:215px;letter-spacing:-0.03em;color:rgba(255,255,255,0.14);white-space:nowrap;">
        <span>RX-0 UNICORN</span><span>RX-0 UNICORN</span>
      </div>
    """, a["b06_para1"], 2800, 300, True)

    a["b06_para2"] = work / "b06_para2.png"
    render_page(browser, """
      <div style="width:2800px;height:300px;display:flex;align-items:center;gap:100px;font-family:'KanitEB';font-size:215px;letter-spacing:-0.03em;color:rgba(200,35,27,0.28);white-space:nowrap;">
        <span>DESTROY MODE</span><span>DESTROY MODE</span>
      </div>
    """, a["b06_para2"], 2800, 300, True)

    a["b06_txt_a"] = work / "b06_txt_a.png"
    render_page(browser, f"""
      <div style="position:absolute;left:84px;top:388px;width:720px;">
        <div class="tier-top" style="color:#E5E5E5;">ตัวแบกกล่อง EX01</div>
        <div class="tier-bot" style="color:#FFFFFF;font-size:98px;margin-top:4px;">บอสตัวจริง</div>
        <div style="width:260px;height:8px;background:{RED};margin-top:10px;"></div>
      </div>
    """, a["b06_txt_a"], transparent=True)

    a["b06_txt_b"] = work / "b06_txt_b.png"
    render_page(browser, f"""
      <div style="position:absolute;left:84px;top:388px;width:720px;">
        <div class="tier-top" style="color:#E5E5E5;">ตอนหน้าอยากดูตัวไหน</div>
        <div style="display:flex;align-items:baseline;gap:14px;margin-top:4px;">
          <div class="tier-bot" style="color:#FFFFFF;font-size:92px;">เมนต์บอกเลย</div>
          <div style="width:24px;height:24px;border-radius:50%;background:{RED};transform:translateY(-8px);"></div>
        </div>
        <div style="display:inline-block;margin-top:14px;padding:7px 20px;background:{RED};color:#FFFFFF;font-family:'KanitB';font-size:27px;letter-spacing:0.04em;">
          @tk.tabletop · GUNDAM ASSEMBLE
        </div>
      </div>
    """, a["b06_txt_b"], transparent=True)

    return a


def resize_cutout_png(src: Path, dst: Path, max_w: int, max_h: int) -> tuple[int, int]:
    img = Image.open(src).convert("RGBA")
    scale = min(max_w / img.width, max_h / img.height)
    nw, nh = max(1, int(round(img.width * scale))), max(1, int(round(img.height * scale)))
    out = img.resize((nw, nh), Image.Resampling.LANCZOS)
    out.save(dst)
    return nw, nh


def ease_expr(t0: float, dur: float, dist: float) -> str:
    return f"if(lt(t,{t0:.3f}),{dist:.1f},if(gt(t,{t0+dur:.3f}),0,{dist:.1f}*pow(1-(t-{t0:.3f})/{dur:.3f},3)))"


def render_beat_b01(a: dict[str, Path], cut_bw: Path, cw: int, ch: int, dur: float, out_mp4: Path) -> None:
    # Center cutout cleanly below text (Y ~860..1600)
    cx = int(480 - cw / 2)
    cy = int(1620 - ch)
    ox = int(480 - 320)
    oy = int(1180 - 320)
    fc = ";".join([
        "[0:v]format=rgba[bg]",
        f"[1:v]format=rgba,rotate='t*0.18':c=none:ow=640:oh=640[orb]",
        "[bg][orb]overlay=x=" + str(ox) + ":y=" + str(oy) + "[s1]",
        f"[2:v]format=rgba[cut]",
        f"[s1][cut]overlay=x='{cx}+({ease_expr(0.0, 0.36, 42)})-t*9':y={cy}[s2]",
        "[3:v]format=rgba[txt]",
        # Frame-0 instant visibility (0ms fade!) with tiny crisp settle
        f"[s2][txt]overlay=x=0:y='0+({ease_expr(0.0, 0.14, 8)})',format=yuv420p[vout]",
    ])
    run_ffmpeg([
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b01_bg"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b01_orbit"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(cut_bw),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b01_txt"]),
        "-filter_complex", fc, "-map", "[vout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), "-t", f"{dur:.3f}",
        "-movflags", "+faststart", str(out_mp4),
    ])


def render_beat_b02(a: dict[str, Path], cut_bw: Path, cw: int, ch: int, dur: float, out_mp4: Path) -> None:
    cx = int(480 - cw / 2)
    cy = int(1468 - ch)
    fc = ";".join([
        "[0:v]format=rgba[bg]",
        "[1:v]format=rgba[ntd]",
        f"[bg][ntd]overlay=x='-180-t*55':y=1470[s1]",
        "[2:v]format=rgba,rotate='t*0.85':c=none:ow=120:oh=120[star]",
        "[s1][star]overlay=x=736:y=292[s2]",
        "[3:v]format=rgba[cut]",
        f"[s2][cut]overlay=x={cx}:y='{cy}+({ease_expr(0.0, 0.34, 34)})-t*4'[s3]",
        "[4:v]format=rgba,fade=t=in:st=0.05:d=0.16:alpha=1[txt]",
        f"[s3][txt]overlay=x=0:y='0+({ease_expr(0.05, 0.20, 18)})',format=yuv420p[vout]",
    ])
    run_ffmpeg([
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b02_bg"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b02_ntd"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["star_blk"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(cut_bw),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b02_txt"]),
        "-filter_complex", fc, "-map", "[vout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), "-t", f"{dur:.3f}",
        "-movflags", "+faststart", str(out_mp4),
    ])


def render_beat_b03(a: dict[str, Path], cut_rim: Path, cw: int, ch: int, dur: float, out_mp4: Path, badge_t: float) -> None:
    cx = int(495 - cw / 2)
    cy = int(1705 - ch)
    fc = ";".join([
        "[0:v]format=rgba[bg]",
        "[1:v]format=rgba[para]",
        "[bg][para]overlay=x='-920+t*85':y=735[s1]",
        "[2:v]format=rgba,rotate='t*0.9':c=none:ow=120:oh=120[star]",
        "[s1][star]overlay=x=82:y=248[s2]",
        "[3:v]format=rgba[cut]",
        f"[s2][cut]overlay=x='{cx}-({ease_expr(0.0, 0.35, 36)})+t*10':y={cy}[s3]",
        "[4:v]format=rgba,fade=t=in:st=0.04:d=0.16:alpha=1[txt]",
        f"[s3][txt]overlay=x=0:y='0+({ease_expr(0.04, 0.20, 18)})'[s4]",
        f"[5:v]format=rgba,fade=t=in:st={badge_t:.3f}:d=0.14:alpha=1[bdg]",
        f"[s4][bdg]overlay=x=0:y='0+({ease_expr(badge_t, 0.18, 16)})':enable='gte(t,{badge_t:.3f})',format=yuv420p[vout]",
    ])
    run_ffmpeg([
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b03_bg"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b03_para"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["star_wht"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(cut_rim),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b03_txt"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b03_badge"]),
        "-filter_complex", fc, "-map", "[vout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), "-t", f"{dur:.3f}",
        "-movflags", "+faststart", str(out_mp4),
    ])


def render_beat_b04(a: dict[str, Path], cut_col: Path, cw: int, ch: int, dur: float, out_mp4: Path, spec_t: float) -> None:
    cx = int(490 - cw / 2)
    cy = int(1700 - ch)
    bar_prog = "(1-pow(1-clip((T-0.12)/0.45,0,1),3))"
    fc = ";".join([
        "[0:v]format=rgba[bg]",
        "[1:v]format=rgba[para]",
        "[bg][para]overlay=x='-80-t*90':y=730[s1]",
        "[2:v]format=rgba[cut]",
        f"[s1][cut]overlay=x='{cx}+({ease_expr(0.0, 0.38, 46)})-t*9':y={cy}[s2]",
        "[3:v]format=rgba,fade=t=in:st=0.04:d=0.16:alpha=1[txt]",
        f"[s2][txt]overlay=x=0:y='0+({ease_expr(0.04, 0.20, 18)})'[s3]",
        f"[4:v]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='alpha(X,Y)*lte(X,560*{bar_prog})'[bar]",
        "[s3][bar]overlay=x=84:y=528:enable='gte(t,0.12)'[s4]",
        f"[5:v]format=rgba,fade=t=in:st={spec_t:.3f}:d=0.16:alpha=1[spc]",
        f"[s4][spc]overlay=x=0:y='0+({ease_expr(spec_t, 0.20, 16)})':enable='gte(t,{spec_t:.3f})',format=yuv420p[vout]",
    ])
    run_ffmpeg([
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b04_bg"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b04_para"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(cut_col),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b04_txt"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b04_bar"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b04_spec"]),
        "-filter_complex", fc, "-map", "[vout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), "-t", f"{dur:.3f}",
        "-movflags", "+faststart", str(out_mp4),
    ])


def render_beat_b05(a: dict[str, Path], cut_bw: Path, cw: int, ch: int, dur: float, out_mp4: Path, p1_t: float, p2_t: float) -> None:
    # Perched cleanly atop the monolith (top ledge at Y=1285)
    cx = int(480 - cw / 2)
    cy = int(1292 - ch)
    fc = ";".join([
        "[0:v]format=rgba[bg]",
        "[1:v]format=rgba[cut]",
        f"[bg][cut]overlay=x={cx}:y='{cy}+({ease_expr(0.0, 0.30, 26)})-t*2'[s1]",
        "[2:v]format=rgba,fade=t=in:st=0.05:d=0.16:alpha=1[txt]",
        f"[s1][txt]overlay=x=0:y='0+({ease_expr(0.05, 0.20, 18)})'[s2]",
        f"[3:v]format=rgba,fade=t=in:st={p1_t:.3f}:d=0.14:alpha=1[p1]",
        f"[s2][p1]overlay=x=0:y='0+({ease_expr(p1_t, 0.18, 14)})':enable='gte(t,{p1_t:.3f})'[s3]",
        f"[4:v]format=rgba,fade=t=in:st={p2_t:.3f}:d=0.14:alpha=1[p2]",
        f"[s3][p2]overlay=x=0:y='0+({ease_expr(p2_t, 0.18, 14)})':enable='gte(t,{p2_t:.3f})',format=yuv420p[vout]",
    ])
    run_ffmpeg([
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b05_bg"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(cut_bw),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b05_txt"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b05_pill1"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b05_pill2"]),
        "-filter_complex", fc, "-map", "[vout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), "-t", f"{dur:.3f}",
        "-movflags", "+faststart", str(out_mp4),
    ])


def render_beat_b06(a: dict[str, Path], cut_col: Path, cw: int, ch: int, dur: float, out_mp4: Path, swap_t: float) -> None:
    cx = int(490 - cw / 2)
    cy = int(1720 - ch)
    out_start = max(0.25, swap_t - 0.14)
    fc = ";".join([
        "[0:v]format=rgba[bg]",
        "[1:v]format=rgba[p1]",
        "[bg][p1]overlay=x='-40-t*115':y=860[s1]",
        "[2:v]format=rgba[p2]",
        "[s1][p2]overlay=x='-1250+t*115':y=1140[s2]",
        "[3:v]format=rgba[cut]",
        f"[s2][cut]overlay=x='{cx}-32+t*16':y={cy}[s3]",
        # Phase A (Verdict) fades out cleanly before swap_t -> ZERO ghosting!
        f"[4:v]format=rgba,fade=t=in:st=0.04:d=0.16:alpha=1,fade=t=out:st={out_start:.3f}:d=0.12:alpha=1[ta]",
        f"[s3][ta]overlay=x=0:y='0+({ease_expr(0.04, 0.18, 16)})':enable='between(t,0,{swap_t-0.01:.3f})'[s4]",
        # Phase B (Evergreen CTA) pops cleanly at swap_t
        f"[5:v]format=rgba,fade=t=in:st={swap_t:.3f}:d=0.16:alpha=1[tb]",
        f"[s4][tb]overlay=x=0:y='0+({ease_expr(swap_t, 0.20, 18)})':enable='gte(t,{swap_t:.3f})',format=yuv420p[vout]",
    ])
    run_ffmpeg([
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b06_bg"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b06_para1"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b06_para2"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(cut_col),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b06_txt_a"]),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(FPS), "-i", str(a["b06_txt_b"]),
        "-filter_complex", fc, "-map", "[vout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), "-t", f"{dur:.3f}",
        "-movflags", "+faststart", str(out_mp4),
    ])


def pick_pause_time(pauses: list[dict[str, float]], target_frac: float, dur: float, min_t: float, max_t: float) -> float:
    """Choose the best VO silence_end closest to target_frac * dur inside [min_t, max_t]."""
    target = dur * target_frac
    cands = [float(p["end"]) for p in pauses if min_t <= float(p["end"]) <= max_t]
    if cands:
        return min(cands, key=lambda x: abs(x - target))
    return max(min_t, min(max_t, target))


def build_audio_mix(
    timings: dict[str, Any],
    beat_ids: list[str],
    beat_starts: list[float],
    beat_durs: list[float],
    total_dur: float,
    b03_badge_t: float,
    b04_spec_t: float,
    b05_p1_t: float,
    b06_swap_t: float,
    out_wav: Path,
) -> None:
    inputs: list[str] = []
    fc: list[str] = []

    # VO tracks (indices 0..5)
    for i, bid in enumerate(beat_ids):
        wav = Path(timings[bid]["wav"])
        inputs.extend(["-i", str(wav)])
        delay_ms = int(round(beat_starts[i] * 1000))
        fc.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={delay_ms}|{delay_ms}[vo{i}]")

    # BGM track (index 6)
    bgm_idx = len(beat_ids)
    inputs.extend(["-stream_loop", "-1", "-i", str(BGM_PATH)])
    fade_st = max(0.5, total_dur - 0.55)
    fc.append(
        f"[{bgm_idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
        f"atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS,"
        f"volume=0.088,afade=t=in:st=0:d=0.25,afade=t=out:st={fade_st:.3f}:d=0.55[bgm]"
    )

    # Micro-SFX schedule (path, timestamp_s, volume_linear)
    sfx_events: list[tuple[Path, float, float]] = [
        (SFX_IMPACT, 0.00, 0.20),                         # B01 hook punch (-14 dB)
        (SFX_WHOOSH, beat_starts[1], 0.18),               # B02 slide cut (-15 dB)
        (SFX_IMPACT, beat_starts[2], 0.25),               # B03 polarity flip to void black (-12 dB)
        (SFX_POP, beat_starts[2] + b03_badge_t, 0.16),    # B03 RESPONSE LOCKED (-16 dB)
        (SFX_WHOOSH, beat_starts[3], 0.18),               # B04 color reveal (-15 dB)
        (SFX_POP, beat_starts[3] + b04_spec_t, 0.16),     # B04 spec reveal (-16 dB)
        (SFX_WHOOSH, beat_starts[4], 0.18),               # B05 monolith polarity flip (-15 dB)
        (SFX_POP, beat_starts[4] + b05_p1_t, 0.15),       # B05 caveat pill (-16.5 dB)
        (SFX_IMPACT, beat_starts[5], 0.28),               # B06 climax (-11 dB)
        (SFX_POP, beat_starts[5] + b06_swap_t, 0.18),     # B06 CTA swap (-15 dB)
    ]

    mix_labels = [f"[vo{i}]" for i in range(len(beat_ids))] + ["[bgm]"]
    next_idx = bgm_idx + 1
    for s_i, (s_path, s_t, s_vol) in enumerate(sfx_events):
        inputs.extend(["-i", str(s_path)])
        delay_ms = max(0, int(round(s_t * 1000)))
        lbl = f"[sfx{s_i}]"
        fc.append(
            f"[{next_idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
            f"volume={s_vol:.3f},adelay={delay_ms}|{delay_ms}{lbl}"
        )
        mix_labels.append(lbl)
        next_idx += 1

    n_mix = len(mix_labels)
    fc.append(
        f"{''.join(mix_labels)}amix=inputs={n_mix}:normalize=0:duration=longest,"
        f"atrim=0:{total_dur:.3f},alimiter=limit=0.89:attack=3:release=50[aout]"
    )

    run_ffmpeg([
        *inputs,
        "-filter_complex", ";".join(fc),
        "-map", "[aout]",
        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
        str(out_wav),
    ])


def generate_qa_artifacts(mp4_path: Path, beat_starts: list[float], beat_durs: list[float], beat_ids: list[str]) -> None:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="ga_pilot_qa_"))
    try:
        # 1) 6-frame mid-point sheet (3x2)
        mids: list[Path] = []
        for idx, (st, dr, bid) in enumerate(zip(beat_starts, beat_durs, beat_ids)):
            ts = st + min(dr * 0.62, max(0.08, dr - 0.18))
            fp = tmp / f"mid_{idx}.jpg"
            run_ffmpeg(["-ss", f"{ts:.3f}", "-i", str(mp4_path), "-frames:v", "1", "-vf", "scale=420:747", "-q:v", "2", str(fp)])
            mids.append(fp)
        out_6 = QA_DIR / "pilot_6beats_qa.jpg"
        run_ffmpeg([
            *[x for p in mids for x in ("-i", str(p))],
            "-filter_complex",
            "[0:v][1:v][2:v]hstack=inputs=3[r1];[3:v][4:v][5:v]hstack=inputs=3[r2];[r1][r2]vstack=inputs=2[out]",
            "-map", "[out]", "-q:v", "2", str(out_6),
        ])
        print(f"Saved 6-beat QA sheet: {out_6.relative_to(ROOT_DIR)}")

        # 2) 4-frame motion progression strip across B06
        b6_st = beat_starts[5]
        b6_dr = beat_durs[5]
        b6_times = [b6_st + 0.10, b6_st + b6_dr * 0.34, b6_st + b6_dr * 0.68, b6_st + max(0.20, b6_dr - 0.25)]
        strips: list[Path] = []
        for idx, ts in enumerate(b6_times):
            fp = tmp / f"b6_{idx}.jpg"
            run_ffmpeg(["-ss", f"{ts:.3f}", "-i", str(mp4_path), "-frames:v", "1", "-vf", "scale=420:747", "-q:v", "2", str(fp)])
            strips.append(fp)
        out_strip = QA_DIR / "pilot_motion_strip_b06.jpg"
        run_ffmpeg([
            *[x for p in strips for x in ("-i", str(p))],
            "-filter_complex", "[0:v][1:v][2:v][3:v]hstack=inputs=4[out]",
            "-map", "[out]", "-q:v", "2", str(out_strip),
        ])
        print(f"Saved B06 motion strip: {out_strip.relative_to(ROOT_DIR)}")

        # 3) 1:1 native-width (1080px) Thai text-box crop sheet (B01..B06 text regions)
        crop_specs = [
            (beat_starts[0] + 0.25, "crop=1080:300:0:320"),                      # B01 hook
            (beat_starts[1] + beat_durs[1] * 0.65, "crop=1080:320:0:310"),       # B02 setup
            (beat_starts[2] + beat_durs[2] * 0.72, "crop=1080:400:0:390"),       # B03 response + badge
            (beat_starts[3] + beat_durs[3] * 0.75, "crop=1080:420:0:310"),       # B04 magnum + specs
            (beat_starts[4] + beat_durs[4] * 0.78, "crop=1080:420:0:300"),       # B05 caveat + pills
            (beat_starts[5] + max(0.20, beat_durs[5] - 0.30), "crop=1080:360:0:360"),  # B06 CTA
        ]
        crops: list[Path] = []
        for idx, (ts, cr) in enumerate(crop_specs):
            fp = tmp / f"crop_{idx}.png"
            run_ffmpeg(["-ss", f"{ts:.3f}", "-i", str(mp4_path), "-frames:v", "1", "-vf", cr, str(fp)])
            crops.append(fp)
        out_tb = QA_DIR / "pilot_textbox_qa.png"
        run_ffmpeg([
            *[x for p in crops for x in ("-i", str(p))],
            "-filter_complex", "[0:v][1:v][2:v][3:v][4:v][5:v]vstack=inputs=6[out]",
            "-map", "[out]", str(out_tb),
        ])
        print(f"Saved 1:1 Thai text-box QA sheet: {out_tb.relative_to(ROOT_DIR)}")

        # 4) Exact Frame-0 PNG proof
        out_f0 = QA_DIR / "pilot_frame0.png"
        run_ffmpeg(["-ss", "0.000", "-i", str(mp4_path), "-frames:v", "1", str(out_f0)])
        print(f"Saved Frame-0 proof: {out_f0.relative_to(ROOT_DIR)}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def render_pilot() -> None:
    if not TIMINGS_PATH.exists():
        raise FileNotFoundError(f"Missing {TIMINGS_PATH}. Run prepare_episode_tts.py first.")
    for p in (OUT_COLOR, OUT_BW, OUT_RIM):
        if not p.exists():
            raise FileNotFoundError(f"Missing {p}. Run --cutouts-only first.")

    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    beat_ids = ["B01", "B02", "B03", "B04", "B05", "B06"]
    beat_durs = [round(float(timings[b]["duration"]) + BEAT_PAD, 3) for b in beat_ids]
    beat_starts: list[float] = []
    acc = 0.0
    for d in beat_durs:
        beat_starts.append(round(acc, 3))
        acc += d
    total_dur = round(acc, 3)

    print("Beat Schedule:")
    for bid, st, dr in zip(beat_ids, beat_starts, beat_durs):
        print(f"  {bid}: {st:5.2f}s -> {st+dr:5.2f}s ({dr:.2f}s | VO {timings[bid]['duration']:.2f}s)")
    print(f"TOTAL PILOT RUNTIME: {total_dur:.2f}s")

    # Sync mid-beat reveals to VO pauses
    b03_badge_t = pick_pause_time(timings["B03"].get("pauses", []), 0.56, beat_durs[2], 0.80, beat_durs[2] - 0.55)
    b04_spec_t = pick_pause_time(timings["B04"].get("pauses", []), 0.45, beat_durs[3], 0.70, beat_durs[3] - 0.70)
    b05_p1_t = 0.48
    b05_p2_t = pick_pause_time(timings["B05"].get("pauses", []), 0.55, beat_durs[4], 1.15, beat_durs[4] - 0.55)
    b06_swap_t = pick_pause_time(timings["B06"].get("pauses", []), 0.58, beat_durs[5], 1.60, beat_durs[5] - 0.90)
    print(f"Reveal cues -> B03 badge: +{b03_badge_t:.2f}s | B04 spec: +{b04_spec_t:.2f}s | B05 p2: +{b05_p2_t:.2f}s | B06 swap: +{b06_swap_t:.2f}s")

    browser = g.find_browser()
    PILOT_DIR.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="_tmp_work_", dir=str(PILOT_DIR)))
    try:
        print("\nRendering HarfBuzz/Chromium RGBA layers...")
        assets = render_assets(browser, work)

        # Prepare pre-sized cutout variants for crisp, fast FFmpeg compositing
        c_b01 = work / "c_b01.png"
        c_b02 = work / "c_b02.png"
        c_b03 = work / "c_b03.png"
        c_b04 = work / "c_b04.png"
        c_b05 = work / "c_b05.png"
        c_b06 = work / "c_b06.png"

        w1, h1 = resize_cutout_png(OUT_BW, c_b01, 790, 790)
        w2, h2 = resize_cutout_png(OUT_BW, c_b02, 740, 740)
        w3, h3 = resize_cutout_png(OUT_RIM, c_b03, 810, 810)
        w4, h4 = resize_cutout_png(OUT_COLOR, c_b04, 830, 830)
        w5, h5 = resize_cutout_png(OUT_BW, c_b05, 590, 560)
        w6, h6 = resize_cutout_png(OUT_COLOR, c_b06, 860, 860)

        print("\nRendering 6 standalone beat sub-MP4s (zero ghosting)...")
        m1, m2, m3, m4, m5, m6 = [work / f"beat_{i}.mp4" for i in range(1, 7)]
        render_beat_b01(assets, c_b01, w1, h1, beat_durs[0], m1)
        print("  B01 rendered")
        render_beat_b02(assets, c_b02, w2, h2, beat_durs[1], m2)
        print("  B02 rendered")
        render_beat_b03(assets, c_b03, w3, h3, beat_durs[2], m3, b03_badge_t)
        print("  B03 rendered")
        render_beat_b04(assets, c_b04, w4, h4, beat_durs[3], m4, b04_spec_t)
        print("  B04 rendered")
        render_beat_b05(assets, c_b05, w5, h5, beat_durs[4], m5, b05_p1_t, b05_p2_t)
        print("  B05 rendered")
        render_beat_b06(assets, c_b06, w6, h6, beat_durs[5], m6, b06_swap_t)
        print("  B06 rendered")

        # Concat video stream
        concat_list = work / "beats.txt"
        concat_list.write_text("\n".join(f"file '{p.as_posix()}'" for p in (m1, m2, m3, m4, m5, m6)), encoding="utf-8")
        video_only = work / "video_only.mp4"
        run_ffmpeg([
            "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart",
            str(video_only),
        ])

        # Mix VO + BGM + Micro-SFX
        print("\nMixing PaxaLabs VO + lo-fi BGM + Micro-SFX...")
        mixed_wav = work / "mixed.wav"
        build_audio_mix(
            timings=timings,
            beat_ids=beat_ids,
            beat_starts=beat_starts,
            beat_durs=beat_durs,
            total_dur=total_dur,
            b03_badge_t=b03_badge_t,
            b04_spec_t=b04_spec_t,
            b05_p1_t=b05_p1_t,
            b06_swap_t=b06_swap_t,
            out_wav=mixed_wav,
        )

        # Final mux
        PILOT_DIR.mkdir(parents=True, exist_ok=True)
        run_ffmpeg([
            "-i", str(video_only),
            "-i", str(mixed_wav),
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-shortest", "-movflags", "+faststart",
            str(OUT_MP4),
        ])
        print(f"\nDONE: {OUT_MP4.relative_to(ROOT_DIR)} ({OUT_MP4.stat().st_size:,} bytes | {total_dur:.2f}s)")

        # Save beat timing metadata for reference
        meta = {
            "total_duration": total_dur,
            "beats": [
                {"id": bid, "start": st, "end": round(st + dr, 3), "dur": dr, "vo_dur": timings[bid]["duration"]}
                for bid, st, dr in zip(beat_ids, beat_starts, beat_durs)
            ],
            "cues": {
                "b03_badge_t": round(b03_badge_t, 3),
                "b04_spec_t": round(b04_spec_t, 3),
                "b05_p1_t": round(b05_p1_t, 3),
                "b05_p2_t": round(b05_p2_t, 3),
                "b06_swap_t": round(b06_swap_t, 3),
            },
        }
        (PILOT_DIR / "pilot-unicorn-timings.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

        generate_qa_artifacts(OUT_MP4, beat_starts, beat_durs, beat_ids)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main() -> int:
    configure_stdio()
    parser = argparse.ArgumentParser()
    parser.add_argument("--cutouts-only", action="store_true", help="Only extract Unicorn cutouts and QA sheet.")
    args = parser.parse_args()
    if args.cutouts_only:
        extract_unicorn_cutouts()
        return 0
    render_pilot()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
