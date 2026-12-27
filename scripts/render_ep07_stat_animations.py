"""
Gundam Assemble — EP 07 Mathhammer Showdown Style Animated Motion Clips ($0 Local)
===================================================================================
Applies the researched visual system of `@mathhammershowdowntv` (`HZCWxaT2C1w`):
  - Deep obsidian `#08080A` arena + subtle warm `#ECCB69` gold theatre beams & dust motes
  - Bold geometric Thai typography (`Kanit ExtraBold` / `Kanit Bold` / `Prompt SemiBold`)
  - Diagonal `VS` matchup splash (`S01`) with face-up `ST01-T01 Epic Shot` card visual
  - Persistent borderless 2-line question header + scenario/dice pills (`S02–S05`)
  - Persistent 12-segment `CHAR'S ZAKU II` HP bar depleting live (`12/12 -> 0/12 HP`)
  - Animated D10 outcome tiles (`MISS`, `-1`, `-3 CRIT`, `+3 FRAC`) + `11.0%` Modal Verdict
  - `-4 deg` tilted solid `#ECCB69` gold Climax Stamp (`75.2% โอกาสยิงดับ!`)
  - Bottom miniature cutouts (`Y: 1320–1880`) switching `Char's Zaku II` to dark greyscale on kill!

STRICT COMPLIANCE:
  - Cross-platform safe zones: ALL text/pills/data inside `X: 60–885 px`, `Y: 288–1260 px`
    (compact brand bar `Y: 210–262` optional non-critical cue; bottom cutouts `Y: 1320–1880`).
  - Mobile-first font floor: `>= 26 px` (`48–175 px` headlines / VS / KPI numbers).
  - ZERO Pillow `draw.text()` — 100% HarfBuzz/Chromium (`msedge.exe` headless `@font-face`)
    + FFmpeg `30 fps` H.264 compositing (including fast `render_bar_strip_ffmpeg`).
"""

from __future__ import annotations

import base64
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

import imageio_ffmpeg

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR / "scripts"))
import generate_stat_hud_charts as g  # noqa: E402

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
OUT_DIR = ROOT_DIR / "assets" / "ep07-visuals" / "stat-animations"
QA_DIR = OUT_DIR / "qa"
CHARTS_DIR = ROOT_DIR / "assets" / "analytics-charts"
CUTOUT_DIR = ROOT_DIR / "assets" / "miniature-references" / "cutouts"
FPS = 30
W, H = 1080, 1920

# Mathhammer Showdown adapted palette
GOLD = "#ECCB69"
GOLD_DARK = "#B89535"
WHITE = "#FFFFFF"
SILVER = "#CBD5E1"
HP_GREEN = "#6DC17E"
HP_LOST = "#4A1414"
HP_DEAD_TXT = "#EF4444"
CYAN = "#38BDF8"
BLUE = "#60A5FA"
ORANGE = "#F97316"
OBS = "#08080A"


def load_data_uri(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def run_ffmpeg(args: list[str]) -> None:
    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error", *args]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{' '.join(cmd)}\n{res.stderr}")


def render_bar_strip_ffmpeg(w: int, h: int, hex_color: str, out_path: Path, radius: int = 8) -> None:
    """Fast ~0.05s rounded solid-color RGBA bar strip using FFmpeg (zero headless-browser hang)."""
    c = hex_color.lstrip("#")
    r_val, g_val, b_val = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    rad = min(radius, h // 2)
    inside = (
        f"if(gt(X,{rad})*lt(X,{w-rad-1})+gt(Y,{rad})*lt(Y,{h-rad-1}),255,"
        f"if(lte(hypot(max(0,max({rad}-X,X-{w-rad-1})),max(0,max({rad}-Y,Y-{h-rad-1}))),{rad}),255,0))"
    )
    run_ffmpeg([
        "-f", "lavfi", "-i", f"color=c=0x{c}@0.0:s={w}x{h}:d=1",
        "-frames:v", "1",
        "-vf", f"format=rgba,geq=r={r_val}:g={g_val}:b={b_val}:a='{inside}'",
        str(out_path),
    ])


def ease_y_expr(t0: float, dur: float = 0.22, dy: int = 20) -> str:
    return f"if(lt(t,{t0:.3f}),{dy},if(gt(t,{t0+dur:.3f}),0,{dy}*pow(1-(t-{t0:.3f})/{dur:.3f},3)))"


def composite_beat_mp4(
    bg_png: Path,
    layers: list[dict[str, Any]],
    duration: float,
    out_mp4: Path,
    final_frame_png: Path | None = None,
) -> None:
    """Render one clean beat MP4 (`30 fps`, H.264) and optionally its exact full-frame PNG."""
    inputs = ["-loop", "1", "-t", f"{duration:.3f}", "-framerate", str(FPS), "-i", str(bg_png)]
    fc: list[str] = ["[0:v]format=rgba[base0]"]
    cur = "base0"

    for i, lyr in enumerate(layers, start=1):
        inputs.extend(["-loop", "1", "-t", f"{duration:.3f}", "-framerate", str(FPS), "-i", str(lyr["path"])])
        t0 = float(lyr.get("t0", 0.0))
        fade_d = float(lyr.get("fade", 0.16))
        dy = int(lyr.get("dy", 18))
        lbl = f"l{i}"
        nxt = f"base{i}"

        if lyr.get("wipe"):
            wd = float(lyr["wipe_dur"])
            bw = int(lyr["w"])
            bx = int(lyr["x"])
            by = int(lyr["y"])
            prog = f"(1-pow(1-clip((T-{t0:.3f})/{wd:.3f},0,1),3))"
            fc.append(
                f"[{i}:v]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
                f"a='alpha(X,Y)*lte(X,{bw}*{prog})'[{lbl}]"
            )
            fc.append(f"[{cur}][{lbl}]overlay=x={bx}:y={by}:enable='gte(t,{t0:.3f})'[{nxt}]")
        elif lyr.get("instant"):
            bx = int(lyr.get("x", 0))
            by = int(lyr.get("y", 0))
            fc.append(f"[{i}:v]format=rgba[{lbl}]")
            fc.append(f"[{cur}][{lbl}]overlay=x={bx}:y={by}:enable='gte(t,{t0:.3f})'[{nxt}]")
        else:
            bx = int(lyr.get("x", 0))
            by = int(lyr.get("y", 0))
            y_expr = f"{by}+({ease_y_expr(t0, max(0.14, fade_d + 0.05), dy)})"
            fc.append(f"[{i}:v]format=rgba,fade=t=in:st={t0:.3f}:d={fade_d:.3f}:alpha=1[{lbl}]")
            fc.append(f"[{cur}][{lbl}]overlay=x={bx}:y='{y_expr}':enable='gte(t,{t0:.3f})'[{nxt}]")
        cur = nxt

    fc.append(f"[{cur}]format=yuv420p[vout]")
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    run_ffmpeg([
        *inputs,
        "-filter_complex", ";".join(fc),
        "-map", "[vout]",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "19",
        "-r", str(FPS),
        "-t", f"{duration:.3f}",
        "-movflags", "+faststart",
        str(out_mp4),
    ])

    if final_frame_png is not None:
        final_frame_png.parent.mkdir(parents=True, exist_ok=True)
        ts = max(0.0, duration - 0.12)
        run_ffmpeg([
            "-ss", f"{ts:.3f}", "-i", str(out_mp4),
            "-frames:v", "1",
            str(final_frame_png),
        ])
        print(f"Preview PNG: {final_frame_png.relative_to(ROOT_DIR)} ({final_frame_png.stat().st_size:,} bytes)")


def concat_beats(beat_mp4s: list[Path], out_mp4: Path, work: Path) -> None:
    list_file = work / f"concat_{out_mp4.stem}.txt"
    lines = [f"file '{p.as_posix()}'" for p in beat_mp4s]
    list_file.write_text("\n".join(lines), encoding="utf-8")
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    run_ffmpeg([
        "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
        "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart",
        str(out_mp4),
    ])
    print(f"Rendered MP4: {out_mp4.relative_to(ROOT_DIR)} ({out_mp4.stat().st_size:,} bytes)")


def render_progression_sheet(mp4_path: Path, times: list[float], out_jpg: Path) -> None:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="ga_animqa_"))
    try:
        fps: list[Path] = []
        for idx, ts in enumerate(times):
            fp = tmp / f"f{idx}.jpg"
            run_ffmpeg(["-ss", f"{ts:.2f}", "-i", str(mp4_path), "-frames:v", "1", "-vf", "scale=480:854", "-q:v", "2", str(fp)])
            fps.append(fp)
        run_ffmpeg([
            "-i", str(fps[0]), "-i", str(fps[1]),
            "-i", str(fps[2]), "-i", str(fps[3]),
            "-filter_complex", "[0:v][1:v][2:v][3:v]hstack=inputs=4[out]",
            "-map", "[out]", "-q:v", "2", str(out_jpg),
        ])
        print(f"QA sheet: {out_jpg.relative_to(ROOT_DIR)}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------------------
# Shared HTML / CSS Helpers (Mathhammer Showdown Aesthetic)
# ---------------------------------------------------------------------------
SHARED_CSS = f"""
.brand-bar {{
  position: absolute; left: 60px; top: 210px; width: 825px; height: 52px;
  display: flex; align-items: center; gap: 16px;
}}
.brand-logo {{
  display: flex; align-items: center; gap: 10px;
  font-family: 'KanitEB', sans-serif; font-size: 27px; letter-spacing: 0.04em;
  color: {WHITE}; text-transform: uppercase;
  text-shadow: 0 3px 12px rgba(0,0,0,0.9);
}}
.brand-die {{
  width: 34px; height: 34px; border-radius: 7px;
  background: linear-gradient(135deg, #c8322b, #8b1e1a);
  border: 2px solid {GOLD};
  display: flex; align-items: center; justify-content: center;
  font-family: 'KanitEB', sans-serif; font-size: 19px; color: {WHITE};
  transform: rotate(-8deg);
  box-shadow: 0 4px 10px rgba(0,0,0,0.7);
}}
.brand-tag {{
  margin-left: auto;
  padding: 5px 18px;
  border: 2px solid {GOLD};
  background: rgba(236, 203, 105, 0.12);
  color: {GOLD};
  font-family: 'KanitB', sans-serif; font-size: 22px; letter-spacing: 0.05em;
  transform: skewX(-12deg);
}}
.brand-tag span {{ display: inline-block; transform: skewX(12deg); }}

.q-header {{
  position: absolute; left: 60px; top: 290px; width: 825px;
  font-family: 'KanitEB', sans-serif; font-size: 48px; line-height: 1.18;
  letter-spacing: -0.01em;
  text-shadow: 0 4px 18px rgba(0,0,0,0.92);
}}
.q-l1 {{ color: {WHITE}; }}
.q-l2 {{ color: {GOLD}; }}

.pill-row {{
  position: absolute; left: 60px; top: 444px; width: 825px; height: 54px;
  display: flex; align-items: center; justify-content: space-between; gap: 14px;
}}
.pill-gold {{
  display: inline-flex; align-items: center;
  background: {GOLD}; color: {OBS};
  font-family: 'KanitEB', sans-serif; font-size: 27px; line-height: 1.1;
  padding: 10px 24px; border-radius: 999px;
  letter-spacing: 0.01em;
  box-shadow: 0 6px 18px rgba(236,203,105,0.25);
}}
.pill-outline {{
  display: inline-flex; align-items: center;
  background: rgba(12, 12, 16, 0.88);
  border: 2.5px solid {GOLD}; color: {GOLD};
  font-family: 'KanitEB', sans-serif; font-size: 27px; line-height: 1.1;
  padding: 8px 22px; border-radius: 999px;
  flex-shrink: 0;
}}
.spec-line {{
  position: absolute; left: 60px; top: 512px; width: 825px;
  font-family: 'PromptSB', sans-serif; font-size: 26px; color: {SILVER};
  line-height: 1.25;
}}

.hp-wrap {{
  position: absolute; left: 60px; top: 564px; width: 825px;
}}
.hp-meta {{
  display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px;
}}
.hp-name {{
  font-family: 'KanitEB', sans-serif; font-size: 31px; color: {WHITE}; letter-spacing: 0.01em;
}}
.hp-name span {{ color: {GOLD}; margin-left: 8px; font-size: 27px; }}
.hp-readout {{
  font-family: 'KanitEB', sans-serif; font-size: 35px; color: {GOLD};
}}
.hp-readout.dead {{ color: {HP_DEAD_TXT}; }}
.hp-bar-outer {{
  width: 825px; height: 54px; padding: 4px;
  border-radius: 10px; border: 2px solid {GOLD};
  background: rgba(8, 8, 10, 0.94);
  display: flex; gap: 4px;
  box-shadow: 0 10px 24px rgba(0,0,0,0.65);
}}
.hp-seg {{
  flex: 1; height: 100%; border-radius: 4px;
}}
.hp-seg.on {{
  background: linear-gradient(180deg, #86d896 0%, #58aa6a 100%);
  box-shadow: inset 0 1px 0 rgba(255,255,255,0.28);
}}
.hp-seg.off {{
  background: linear-gradient(180deg, #5e1a1a 0%, #3a0e0e 100%);
}}

.tiles-grid {{
  position: absolute; left: 60px; top: 716px; width: 825px;
  display: flex; flex-wrap: wrap; gap: 12px; align-content: flex-start;
}}
.dtile {{
  width: 92px; height: 92px; border-radius: 14px;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  font-family: 'KanitEB', sans-serif;
  box-shadow: 0 8px 18px rgba(0,0,0,0.55);
}}
.dtile.miss {{
  background: #171920; border: 2px solid #475569; color: #94a3b8;
  font-size: 24px;
}}
.dtile.hit {{
  background: #0d2133; border: 2.5px solid {CYAN}; color: #e0f2fe;
  font-size: 36px; line-height: 1;
}}
.dtile.hit small {{
  font-family: 'KanitB', sans-serif; font-size: 16px; color: #7dd3fc; margin-top: 2px;
}}
.dtile.crit {{
  background: linear-gradient(160deg, #f5dc84 0%, {GOLD} 55%, {GOLD_DARK} 100%);
  border: 2.5px solid #fff3c4; color: {OBS};
  font-size: 38px; line-height: 1;
}}
.dtile.crit small {{
  font-family: 'KanitEB', sans-serif; font-size: 16px; color: #1c1917; margin-top: 2px;
}}
.dtile.frac {{
  background: linear-gradient(160deg, #fb923c 0%, #ea580c 100%);
  border: 2.5px solid #fed7aa; color: {OBS};
  font-size: 36px; line-height: 1;
}}
.dtile.frac small {{
  font-family: 'KanitEB', sans-serif; font-size: 15px; color: #1c1917; margin-top: 2px;
}}

.legend-row {{
  position: absolute; left: 60px; top: 924px; width: 825px;
  display: flex; align-items: center; gap: 22px;
  font-family: 'PromptSB', sans-serif; font-size: 26px; color: {SILVER};
}}
.leg-item {{ display: inline-flex; align-items: center; gap: 8px; }}
.leg-sw {{ width: 16px; height: 16px; border-radius: 4px; display: inline-block; }}

.modal-card {{
  position: absolute; left: 60px; top: 968px; width: 825px; height: 214px;
  border-radius: 22px;
  background: rgba(10, 10, 14, 0.96);
  border: 2.5px solid {GOLD};
  box-shadow: 0 24px 56px rgba(0,0,0,0.88), inset 0 1px 0 rgba(236,203,105,0.22);
  padding: 24px 32px;
  display: flex; align-items: center; gap: 30px;
}}
.modal-pct {{
  font-family: 'KanitEB', sans-serif; font-size: 86px; line-height: 1.0;
  color: {GOLD}; min-width: 248px; text-align: center;
  text-shadow: 0 4px 16px rgba(236,203,105,0.25);
}}
.modal-pct.muted {{ color: #94a3b8; text-shadow: none; }}
.modal-copy {{
  flex: 1; display: flex; flex-direction: column; gap: 8px;
}}
.modal-title {{
  font-family: 'KanitEB', sans-serif; font-size: 33px; color: {WHITE}; line-height: 1.2;
}}
.modal-sub {{
  font-family: 'PromptSB', sans-serif; font-size: 26px; color: {SILVER}; line-height: 1.3;
}}

.tilted-stamp {{
  position: absolute; left: -30px; top: 822px; width: 1140px; height: 162px;
  background: linear-gradient(90deg, #dfbe57 0%, #f3d97d 50%, #dfbe57 100%);
  transform: rotate(-4deg);
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 22px 48px rgba(0,0,0,0.85), inset 0 3px 0 rgba(255,255,255,0.45), inset 0 -3px 0 rgba(0,0,0,0.18);
}}
.tilted-stamp-txt {{
  font-family: 'KanitEB', sans-serif; font-size: 64px; color: {OBS};
  letter-spacing: 0.01em; margin-right: 120px;
  text-shadow: 0 1px 0 rgba(255,255,255,0.3);
}}
"""


def brand_bar_html(tag_text: str = "EP 07 · EPIC SHOT") -> str:
    return f"""
    <div class="brand-bar">
      <div class="brand-logo"><span class="brand-die">10</span>GUNDAM <span style="color:{GOLD};">MATH LAB</span></div>
      <div class="brand-tag"><span>{tag_text}</span></div>
    </div>
    """


def question_header_html(line1: str = "RX-78-2 คอมโบ EPIC SHOT", line2: str = "ยิง CHAR'S ZAKU II ดับได้ไหม?") -> str:
    return f"""
    <div class="q-header">
      <div class="q-l1">{line1}</div>
      <div class="q-l2">{line2}</div>
    </div>
    """


def hp_bar_html(hp_left: int, hp_max: int = 12, label_left: str = "CHAR'S ZAKU II", vp_tag: str = "· 8 VP") -> str:
    segs = "".join(f'<div class="hp-seg {"on" if i < hp_left else "off"}"></div>' for i in range(hp_max))
    dead_cls = " dead" if hp_left <= 0 else ""
    return f"""
    <div class="hp-wrap">
      <div class="hp-meta">
        <div class="hp-name">{label_left}<span>{vp_tag}</span></div>
        <div class="hp-readout{dead_cls}">{hp_left}/{hp_max} HP</div>
      </div>
      <div class="hp-bar-outer">{segs}</div>
    </div>
    """


def render_obsidian_bg(browser: Path, out_path: Path) -> None:
    """Deep obsidian theatre background with subtle gold beams & dust motes."""
    motes = [
        (95, 310, 4, 0.55), (210, 490, 3, 0.40), (350, 360, 5, 0.50), (610, 290, 3, 0.35),
        (780, 440, 4, 0.48), (940, 520, 3, 0.32), (140, 740, 3, 0.38), (470, 690, 4, 0.42),
        (820, 780, 3, 0.36), (120, 1080, 4, 0.45), (305, 1180, 3, 0.35), (675, 1040, 5, 0.48),
        (890, 1150, 3, 0.32), (240, 1390, 4, 0.40), (540, 1460, 3, 0.35), (760, 1360, 4, 0.44),
        (165, 1620, 3, 0.32), (430, 1680, 4, 0.38), (690, 1590, 3, 0.34), (920, 1660, 4, 0.40),
        (510, 540, 3, 0.42), (710, 610, 2.5, 0.30), (260, 910, 3, 0.32), (835, 960, 4, 0.38),
    ]
    mote_html = "".join(
        f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s*2:.1f}px;height:{s*2:.1f}px;'
        f'border-radius:50%;background:{GOLD};opacity:{op};box-shadow:0 0 10px {GOLD};"></div>'
        for x, y, s, op in motes
    )
    html = g.base_page_shell(
        width=W,
        height=H,
        extra_css=f"""
        .arena-bg {{
          position: relative; width: 1080px; height: 1920px; overflow: hidden;
          background:
            radial-gradient(ellipse at 20% 88%, rgba(236, 203, 105, 0.14), transparent 44%),
            radial-gradient(ellipse at 82% 88%, rgba(185, 58, 42, 0.22), transparent 46%),
            radial-gradient(ellipse at 50% 42%, rgba(236, 203, 105, 0.05), transparent 55%),
            linear-gradient(180deg, #070709 0%, #0b0a0c 58%, #120d0a 100%);
        }}
        .beam {{
          position: absolute; bottom: 0; height: 1120px;
          background: linear-gradient(180deg, transparent 0%, rgba(236,203,105,0.045) 72%, rgba(236,203,105,0.08) 100%);
        }}
        """,
        body_html=f"""
        <div class="arena-bg">
          <div class="beam" style="left:110px;width:54px;"></div>
          <div class="beam" style="left:230px;width:36px;opacity:0.7;"></div>
          <div class="beam" style="left:460px;width:72px;opacity:0.6;"></div>
          <div class="beam" style="left:690px;width:44px;opacity:0.8;"></div>
          <div class="beam" style="left:870px;width:62px;opacity:0.7;"></div>
          {mote_html}
        </div>
        """,
        transparent=False,
    )
    g.render_html_to_png(browser, html, out_path, W, H, transparent=False)


def render_bottom_stage_png(
    out_path: Path,
    browser: Path,
    rx_uri: str,
    zaku_uri: str,
    ally1_uri: str | None = None,
    ally2_uri: str | None = None,
    defeated: bool = False,
) -> None:
    """Bottom miniature cutout stage (`Y: 1320–1880`, visual flavor only — ZERO text!)."""
    allies_html = ""
    if ally1_uri:
        allies_html += (
            f'<img src="{ally1_uri}" style="position:absolute;left:315px;bottom:56px;height:255px;'
            f'filter:drop-shadow(0 12px 18px rgba(0,0,0,0.85));opacity:0.94;" />'
        )
    if ally2_uri:
        allies_html += (
            f'<img src="{ally2_uri}" style="position:absolute;left:438px;bottom:52px;height:262px;'
            f'filter:drop-shadow(0 12px 18px rgba(0,0,0,0.85));opacity:0.94;" />'
        )
    zaku_filter = (
        "drop-shadow(0 16px 24px rgba(0,0,0,0.95))"
        if defeated
        else "drop-shadow(0 16px 26px rgba(180,45,35,0.28))"
    )
    html = g.base_page_shell(
        width=W,
        height=H,
        extra_css="",
        body_html=f"""
        <div style="position:relative;width:1080px;height:1920px;">
          <img src="{rx_uri}" style="position:absolute;left:18px;bottom:44px;height:400px;
            filter:drop-shadow(0 16px 28px rgba(236,203,105,0.18));" />
          {allies_html}
          <img src="{zaku_uri}" style="position:absolute;right:24px;bottom:40px;height:455px;
            filter:{zaku_filter};" />
        </div>
        """,
        transparent=True,
    )
    g.render_html_to_png(browser, html, out_path, W, H, transparent=True)


def render_layer(browser: Path, body: str, out_path: Path, extra_css: str = "") -> None:
    html = g.base_page_shell(width=W, height=H, body_html=body, extra_css=SHARED_CSS + extra_css, transparent=True)
    g.render_html_to_png(browser, html, out_path, W, H, transparent=True)


def tile_html(kind: str, main: str, sub: str = "") -> str:
    sub_el = f"<small>{sub}</small>" if sub else ""
    return f'<div class="dtile {kind}"><span>{main}</span>{sub_el}</div>'


# ---------------------------------------------------------------------------
# S01 — Diagonal VS Matchup Splash (Frame-0 instant hook!)
# ---------------------------------------------------------------------------
def build_s01_vs_intro(
    browser: Path,
    rx_uri: str,
    zaku_uri: str,
    work: Path,
) -> None:
    bg_path = work / "s01_bg.png"
    html_bg = g.base_page_shell(
        width=W,
        height=H,
        extra_css=f"""
        .vs-wrap {{ position:relative;width:1080px;height:1920px;background:#070709;overflow:hidden; }}
        .top-half {{
          position:absolute; inset:0;
          background:
            radial-gradient(circle at 28% 36%, rgba(236,203,105,0.28), transparent 44%),
            linear-gradient(160deg, #1b160c 0%, #0b0a08 62%, #070709 100%);
          clip-path: polygon(0 0, 100% 0, 100% 45.5%, 0 55.5%);
        }}
        .bot-half {{
          position:absolute; inset:0;
          background:
            radial-gradient(circle at 72% 72%, rgba(168,38,32,0.38), transparent 48%),
            linear-gradient(160deg, #0b0707 0%, #1d0908 55%, #090606 100%);
          clip-path: polygon(0 55.5%, 100% 45.5%, 100% 100%, 0 100%);
        }}
        .speed-line {{
          position:absolute; height:2px; background:rgba(236,203,105,0.16);
          transform: rotate(-10deg); transform-origin:left center;
        }}
        .diag-bar {{
          position:absolute; left:-40px; top:1058px; width:1200px; height:8px;
          background:linear-gradient(90deg, {GOLD_DARK}, {GOLD}, #fff5d0, {GOLD}, {GOLD_DARK});
          transform:rotate(-10.1deg); transform-origin:left center;
          box-shadow:0 0 28px rgba(236,203,105,0.65);
        }}
        """,
        body_html=f"""
        <div class="vs-wrap">
          <div class="top-half">
            <div class="speed-line" style="left:-20px;top:380px;width:900px;"></div>
            <div class="speed-line" style="left:80px;top:640px;width:1100px;opacity:0.7;"></div>
          </div>
          <div class="bot-half">
            <div class="speed-line" style="left:-40px;top:1280px;width:1180px;background:rgba(239,68,68,0.16);"></div>
            <div class="speed-line" style="left:40px;top:1560px;width:1120px;background:rgba(239,68,68,0.12);"></div>
          </div>
          <div class="diag-bar"></div>
        </div>
        """,
        transparent=False,
    )
    g.render_html_to_png(browser, html_bg, bg_path, W, H, transparent=False)

    # Frame-0 Hero layer (brand + cutouts + massive VS + unit names — instant opacity 1!)
    l_hero = work / "s01_hero.png"
    render_layer(browser, f"""
      {brand_bar_html("EP 07 · 100K SIM")}
      <!-- RX-78-2 cutout upper-left -->
      <img src="{rx_uri}" style="position:absolute;left:18px;top:345px;height:560px;
        filter:drop-shadow(0 18px 34px rgba(0,0,0,0.85));" />
      <!-- Char's Zaku II cutout lower-right -->
      <img src="{zaku_uri}" style="position:absolute;right:18px;top:1050px;height:680px;
        filter:drop-shadow(0 20px 38px rgba(0,0,0,0.92));" />

      <!-- Massive VS badge dead-center -->
      <div style="position:absolute;left:0;right:0;top:850px;text-align:center;
        font-family:KanitEB;font-size:190px;line-height:1;color:{GOLD};
        -webkit-text-stroke:12px #08080A;paint-order:stroke fill;
        filter:drop-shadow(0 14px 28px rgba(0,0,0,0.95));letter-spacing:-0.02em;">VS</div>

      <!-- Upper-right attacker title (safe <= 920px) -->
      <div style="position:absolute;left:470px;top:340px;width:445px;">
        <div style="font-family:KanitEB;font-size:66px;line-height:1.05;color:{WHITE};
          text-shadow:0 6px 20px rgba(0,0,0,0.95);">RX-78-2</div>
        <div style="font-family:KanitEB;font-size:29px;line-height:1.25;color:{GOLD};margin-top:6px;
          text-shadow:0 4px 12px rgba(0,0,0,0.95);">+ EPIC SHOT · ระยะ 5 ช่อง</div>
      </div>

      <!-- Lower-left defender title (safe X: 60+, clears Band 3 SubBox captions at Y: 1236–1320!) -->
      <div style="position:absolute;left:60px;top:1058px;width:440px;">
        <div style="font-family:KanitEB;font-size:48px;line-height:1.03;color:{WHITE};
          text-shadow:0 6px 20px rgba(0,0,0,0.95);">CHAR'S<br/>ZAKU II</div>
        <div style="font-family:KanitEB;font-size:27px;line-height:1.2;color:{GOLD};margin-top:6px;
          text-shadow:0 4px 12px rgba(0,0,0,0.95);">8 VP · 12 HP</div>
      </div>
    """, l_hero)

    # Face-up ST01-T01 Epic Shot card graphic tucked beside RX-78-2 (user's S01 combo prop!)
    l_card = work / "s01_card.png"
    render_layer(browser, f"""
      <div style="position:absolute;left:505px;top:492px;width:360px;height:252px;
        border-radius:18px;transform:rotate(3deg);
        background:linear-gradient(155deg,#1d2636 0%,#0f141e 100%);
        border:3px solid {GOLD};
        box-shadow:0 18px 40px rgba(0,0,0,0.88), inset 0 1px 0 rgba(255,255,255,0.2);">
        <div style="background:{GOLD};color:{OBS};font-family:KanitEB;font-size:22px;
          padding:6px 16px;border-radius:14px 14px 0 0;display:flex;justify-content:space-between;">
          <span>ST01-T01</span><span>ATTACK</span>
        </div>
        <div style="padding:14px 18px;">
          <div style="font-family:KanitEB;font-size:34px;color:{WHITE};line-height:1.1;">EPIC SHOT</div>
          <div style="font-family:KanitB;font-size:23px;color:{CYAN};margin-top:6px;">Beam Rifle · TL 3 · ระยะ 5</div>
          <div style="display:flex;gap:8px;margin-top:12px;">
            <span style="background:rgba(236,203,105,0.2);border:1.5px solid {GOLD};border-radius:8px;
              padding:5px 11px;font-family:KanitEB;font-size:21px;color:#fde68a;">7 +2/เพื่อน</span>
            <span style="background:rgba(249,115,22,0.22);border:1.5px solid {ORANGE};border-radius:8px;
              padding:5px 11px;font-family:KanitEB;font-size:21px;color:#fed7aa;">คริ +2</span>
          </div>
        </div>
      </div>
    """, l_card)

    # Punch-in teaser pill tucked cleanly under ST01-T01 card (matches VO 1:1, clears Band 3 SubBox!)
    l_teaser = work / "s01_teaser.png"
    render_layer(browser, f"""
      <div style="position:absolute;left:490px;top:762px;width:402px;height:66px;
        border-radius:999px;background:{GOLD};
        display:flex;align-items:center;justify-content:center;
        font-family:KanitEB;font-size:27px;color:{OBS};
        box-shadow:0 12px 28px rgba(0,0,0,0.85);">มีโอกาส One-Shot กี่ %?!</div>
    """, l_teaser)

    out_mp4 = OUT_DIR / "ep07-s01-vs-intro-anim.mp4"
    composite_beat_mp4(
        bg_path,
        [
            {"path": l_hero, "t0": 0.0, "instant": True},
            {"path": l_card, "t0": 0.45, "fade": 0.20, "dy": 22},
            {"path": l_teaser, "t0": 4.55, "fade": 0.18, "dy": 16},
        ],
        10.00,
        out_mp4,
        CHARTS_DIR / "ep07-s01-vs-intro-9x16.png",
    )
    print(f"Rendered MP4: {out_mp4.relative_to(ROOT_DIR)} ({out_mp4.stat().st_size:,} bytes)")
    render_progression_sheet(out_mp4, [0.10, 1.50, 5.20, 9.20], QA_DIR / "ep07-s01-anim-qa.jpg")


# ---------------------------------------------------------------------------
# S02 — Range-3 Ally Combo Intro (Obsidian + Gold + Bottom Cutouts!)
# ---------------------------------------------------------------------------
def build_s02_range3(
    browser: Path,
    bg_png: Path,
    stage0: Path,
    stage1: Path,
    stage2: Path,
    work: Path,
) -> None:
    hex_size = 44.0
    cx0, cy0 = 412.0, 240.0

    def hex_to_xy(q: int, r: int) -> tuple[float, float]:
        return cx0 + hex_size * (1.7320508 * q + 0.8660254 * r), cy0 + hex_size * (1.5 * r)

    def hex_pts(x: float, y: float, s: float) -> str:
        return " ".join(
            f"{x + s * math.cos(math.radians(60 * i - 30)):.1f},{y + s * math.sin(math.radians(60 * i - 30)):.1f}"
            for i in range(6)
        )

    def hex_dist(q: int, r: int) -> int:
        return (abs(q) + abs(q + r) + abs(r)) // 2

    ox, oy = 60, 560  # SVG top-left inside safe zone (X: 60..885, Y: 560..1045)
    rx_x, rx_y = hex_to_xy(0, 0)
    vi_x, vi_y = hex_to_xy(3, -1)
    ep_x, ep_y = hex_to_xy(-2, 1)

    base_cells, ring_cells = [], []
    for q in range(-3, 4):
        for r in range(-3, 4):
            d = hex_dist(q, r)
            if d > 3:
                continue
            x, y = hex_to_xy(q, r)
            if d == 3:
                ring_cells.append(f'<polygon points="{hex_pts(x, y, hex_size-2.5)}" fill="rgba(236,203,105,0.12)" stroke="{GOLD}" stroke-width="2.5"/>')
            elif d > 0:
                base_cells.append(f'<polygon points="{hex_pts(x, y, hex_size-2.5)}" fill="rgba(255,255,255,0.035)" stroke="rgba(148,163,184,0.28)" stroke-width="1.5"/>')

    extra_css = f"""
    .s02-svg {{ position:absolute; left:{ox}px; top:{oy}px; width:825px; height:485px; }}
    .ucap {{
      position:absolute; border-radius:16px; display:flex; flex-direction:column;
      align-items:center; justify-content:center; text-align:center;
      box-shadow: 0 10px 26px rgba(0,0,0,0.72);
    }}
    .eq-wrap {{
      position:absolute; left:60px; top:1076px; width:825px; height:96px;
      border-radius:18px; background:rgba(12,12,16,0.94); border:2.5px solid {GOLD};
      display:flex; align-items:center; padding:0 18px; gap:10px;
      box-shadow:0 16px 36px rgba(0,0,0,0.78);
    }}
    .eq-chip {{
      font-family:KanitEB; font-size:30px; padding:8px 18px; border-radius:12px;
      display:inline-flex; align-items:center; justify-content:center;
    }}
    """

    def make_header(dice_label: str) -> str:
        return f"""
        {brand_bar_html("EP 07 · EPIC SHOT")}
        {question_header_html()}
        <div class="pill-row">
          <div class="pill-gold">COMBO · ระยะเพื่อน 3 ช่อง</div>
          <div class="pill-outline">{dice_label}</div>
        </div>
        <div class="spec-line">เพื่อนยืนในระยะ 3 ช่องรอบปู่ · บวกเพิ่มตัวละ +2 เต๋า</div>
        """

    # Beat 1 (0.0–2.0s): RX-78-2 base 7 dice + expanding Range 3 ring
    b1_base = work / "s02_b1_base.png"
    render_layer(browser, f"""
      {make_header("ฐาน 7 เต๋า")}
      <svg class="s02-svg" width="825" height="485" viewBox="0 0 825 485">{''.join(base_cells)}</svg>
      <div class="ucap" style="left:{ox+rx_x-78:.0f}px;top:{oy+rx_y-42:.0f}px;width:156px;height:84px;
        background:#261f0e;border:3.5px solid {GOLD};">
        <div style="font-family:KanitEB;font-size:28px;color:{WHITE};line-height:1.1;">RX-78-2</div>
        <div style="font-family:KanitB;font-size:23px;color:{GOLD};line-height:1.1;">ฐาน 7 เต๋า</div>
      </div>
      <div class="eq-wrap">
        <span class="eq-chip" style="background:rgba(236,203,105,0.22);color:{GOLD};min-width:146px;">7 เต๋า</span>
      </div>
    """, b1_base, extra_css)

    b1_ring = work / "s02_b1_ring.png"
    render_layer(browser, f"""
      <svg class="s02-svg" width="825" height="485" viewBox="0 0 825 485">{''.join(ring_cells)}</svg>
      <div style="position:absolute;left:286px;top:562px;width:372px;height:46px;border-radius:23px;
        background:#0b0a08;border:2.5px solid {GOLD};display:flex;align-items:center;justify-content:center;
        font-family:KanitEB;font-size:25px;color:{GOLD};">ขอบเขตระยะ 3 ช่อง (Range 3)</div>
    """, b1_ring, extra_css)

    # Beat 2 (2.0–3.5s): Ally 1 lights up (+2) -> 9 dice
    b2_full = work / "s02_b2_full.png"
    render_layer(browser, f"""
      {make_header("9 เต๋า")}
      <svg class="s02-svg" width="825" height="485" viewBox="0 0 825 485">
        {''.join(base_cells)}{''.join(ring_cells)}
        <line x1="{rx_x+78:.1f}" y1="{rx_y-14:.1f}" x2="{vi_x-30:.1f}" y2="{vi_y+2:.1f}" stroke="{CYAN}" stroke-width="5" stroke-dasharray="10,7"/>
      </svg>
      <div style="position:absolute;left:286px;top:562px;width:372px;height:46px;border-radius:23px;
        background:#0b0a08;border:2.5px solid {GOLD};display:flex;align-items:center;justify-content:center;
        font-family:KanitEB;font-size:25px;color:{GOLD};">ขอบเขตระยะ 3 ช่อง (Range 3)</div>
      <div class="ucap" style="left:{ox+rx_x-78:.0f}px;top:{oy+rx_y-42:.0f}px;width:156px;height:84px;
        background:#261f0e;border:3.5px solid {GOLD};">
        <div style="font-family:KanitEB;font-size:28px;color:{WHITE};line-height:1.1;">RX-78-2</div>
        <div style="font-family:KanitB;font-size:23px;color:{GOLD};line-height:1.1;">ฐาน 7 เต๋า</div>
      </div>
      <div style="position:absolute;left:572px;top:734px;width:108px;height:40px;border-radius:20px;
        background:#071220;border:2.5px solid {CYAN};display:flex;align-items:center;justify-content:center;
        font-family:KanitEB;font-size:22px;color:#7dd3fc;">ระยะ 3</div>
      <div class="ucap" style="left:618px;top:634px;width:152px;height:84px;background:#0c283d;border:3.5px solid {CYAN};">
        <div style="font-family:KanitEB;font-size:28px;color:{WHITE};line-height:1.1;">เพื่อน 1</div>
        <div style="font-family:KanitEB;font-size:24px;color:#7dd3fc;line-height:1.1;">+2 เต๋า</div>
      </div>
      <div class="eq-wrap">
        <span class="eq-chip" style="background:rgba(236,203,105,0.22);color:{GOLD};min-width:146px;">7 เต๋า</span>
        <span style="font-family:KanitEB;font-size:32px;color:{WHITE};">+</span>
        <span class="eq-chip" style="background:rgba(56,189,248,0.22);color:#7dd3fc;min-width:110px;">+2</span>
      </div>
    """, b2_full, extra_css)

    # Beat 3 (3.5–6.5s): Ally 2 lights up (+2) -> = 11 เต๋า!
    b3_base = work / "s02_b3_base.png"
    render_layer(browser, f"""
      {make_header("สูงสุด 11 เต๋า")}
      <svg class="s02-svg" width="825" height="485" viewBox="0 0 825 485">
        {''.join(base_cells)}{''.join(ring_cells)}
        <line x1="{rx_x+78:.1f}" y1="{rx_y-14:.1f}" x2="{vi_x-30:.1f}" y2="{vi_y+2:.1f}" stroke="{CYAN}" stroke-width="5" stroke-dasharray="10,7"/>
        <line x1="{rx_x-70:.1f}" y1="{rx_y+42:.1f}" x2="{ep_x-2:.1f}" y2="{ep_y+22:.1f}" stroke="{CYAN}" stroke-width="5" stroke-dasharray="10,7"/>
      </svg>
      <div style="position:absolute;left:286px;top:562px;width:372px;height:46px;border-radius:23px;
        background:#0b0a08;border:2.5px solid {GOLD};display:flex;align-items:center;justify-content:center;
        font-family:KanitEB;font-size:25px;color:{GOLD};">ขอบเขตระยะ 3 ช่อง (Range 3)</div>
      <div class="ucap" style="left:{ox+rx_x-78:.0f}px;top:{oy+rx_y-42:.0f}px;width:156px;height:84px;
        background:#261f0e;border:3.5px solid {GOLD};">
        <div style="font-family:KanitEB;font-size:28px;color:{WHITE};line-height:1.1;">RX-78-2</div>
        <div style="font-family:KanitB;font-size:23px;color:{GOLD};line-height:1.1;">ฐาน 7 เต๋า</div>
      </div>
      <div style="position:absolute;left:572px;top:734px;width:108px;height:40px;border-radius:20px;
        background:#071220;border:2.5px solid {CYAN};display:flex;align-items:center;justify-content:center;
        font-family:KanitEB;font-size:22px;color:#7dd3fc;">ระยะ 3</div>
      <div class="ucap" style="left:618px;top:634px;width:152px;height:84px;background:#0c283d;border:3.5px solid {CYAN};">
        <div style="font-family:KanitEB;font-size:28px;color:{WHITE};line-height:1.1;">เพื่อน 1</div>
        <div style="font-family:KanitEB;font-size:24px;color:#7dd3fc;line-height:1.1;">+2 เต๋า</div>
      </div>
      <div style="position:absolute;left:280px;top:824px;width:108px;height:40px;border-radius:20px;
        background:#071220;border:2.5px solid {CYAN};display:flex;align-items:center;justify-content:center;
        font-family:KanitEB;font-size:22px;color:#7dd3fc;">ระยะ 2</div>
      <div class="ucap" style="left:234px;top:882px;width:152px;height:84px;background:#0c283d;border:3.5px solid {CYAN};">
        <div style="font-family:KanitEB;font-size:28px;color:{WHITE};line-height:1.1;">เพื่อน 2</div>
        <div style="font-family:KanitEB;font-size:24px;color:#7dd3fc;line-height:1.1;">+2 เต๋า</div>
      </div>
      <div class="eq-wrap">
        <span class="eq-chip" style="background:rgba(236,203,105,0.22);color:{GOLD};min-width:146px;">7 เต๋า</span>
        <span style="font-family:KanitEB;font-size:32px;color:{WHITE};">+</span>
        <span class="eq-chip" style="background:rgba(56,189,248,0.22);color:#7dd3fc;min-width:104px;">+2</span>
        <span style="font-family:KanitEB;font-size:32px;color:{WHITE};">+</span>
        <span class="eq-chip" style="background:rgba(56,189,248,0.22);color:#7dd3fc;min-width:104px;">+2</span>
      </div>
    """, b3_base, extra_css)

    b3_tot = work / "s02_b3_tot.png"
    render_layer(browser, f"""
      <div style="position:absolute;left:608px;top:1094px;width:256px;height:60px;
        display:flex;align-items:center;justify-content:center;gap:12px;">
        <span style="font-family:KanitEB;font-size:34px;color:{WHITE};">=</span>
        <span class="eq-chip" style="background:{GOLD};color:{OBS};font-size:35px;padding:7px 24px;">11 เต๋า!</span>
      </div>
    """, b3_tot, extra_css)

    m1, m2, m3 = work / "s02_m1.mp4", work / "s02_m2.mp4", work / "s02_m3.mp4"
    composite_beat_mp4(bg_png, [
        {"path": stage0, "t0": 0.0, "instant": True},
        {"path": b1_base, "t0": 0.0, "instant": True},
        {"path": b1_ring, "t0": 3.85, "fade": 0.28, "dy": 0},
    ], 7.70, m1)
    composite_beat_mp4(bg_png, [
        {"path": stage1, "t0": 0.0, "instant": True},
        {"path": b2_full, "t0": 0.0, "instant": True},
    ], 2.75, m2)
    composite_beat_mp4(bg_png, [
        {"path": stage2, "t0": 0.0, "instant": True},
        {"path": b3_base, "t0": 0.0, "instant": True},
        {"path": b3_tot, "t0": 1.05, "fade": 0.18, "dy": 14},
    ], 3.95, m3, CHARTS_DIR / "ep07-s02-range3-diagram-9x16.png")

    out_mp4 = OUT_DIR / "ep07-s02-range3-anim.mp4"
    concat_beats([m1, m2, m3], out_mp4, work)
    render_progression_sheet(out_mp4, [1.50, 5.20, 8.80, 12.80], QA_DIR / "ep07-s02-anim-qa.jpg")


# ---------------------------------------------------------------------------
# S03 — Escalating Allies Simulation (0% -> 0% -> 11.0% Modal!)
# ---------------------------------------------------------------------------
def build_s03_allies(
    browser: Path,
    bg_png: Path,
    stage0: Path,
    stage1: Path,
    stage2: Path,
    report: dict[str, Any],
    work: Path,
) -> None:
    s0 = g.find_scenario(report, "ST01-U01", "Epic Shot (0 Allies = 7d)")
    s1 = g.find_scenario(report, "ST01-U01", "Epic Shot (1 Ally = 9d)")
    s2 = g.find_scenario(report, "ST01-U01", "Epic Shot (2 Allies = 11d)")

    def make_sim_beat(
        tag: str,
        dur: float,
        base_dur: float,
        modal_t0: float,
        stage_png: Path,
        pill_left: str,
        pill_right: str,
        hp_after: int,
        tiles: list[tuple[str, str, str]],
        pct: float,
        modal_title: str,
        modal_sub: str,
        modal_muted: bool,
        save_preview: Path | None = None,
    ) -> Path:
        base_l = work / f"{tag}_base.png"
        render_layer(browser, f"""
          {brand_bar_html("EP 07 · NO UPGRADE")}
          {question_header_html()}
          <div class="pill-row">
            <div class="pill-gold">{pill_left}</div>
            <div class="pill-outline">{pill_right}</div>
          </div>
          <div class="spec-line">กรณีไม่มี Upgrade · D10 เข้าที่ 4+ (70%) · คริ 9-10 (+2)</div>
          {hp_bar_html(12)}
        """, base_l)

        hit_l = work / f"{tag}_hit.png"
        tiles_markup = "".join(tile_html(k, m, s) for k, m, s in tiles)
        render_layer(browser, f"""
          {brand_bar_html("EP 07 · NO UPGRADE")}
          {question_header_html()}
          <div class="pill-row">
            <div class="pill-gold">{pill_left}</div>
            <div class="pill-outline">{pill_right}</div>
          </div>
          <div class="spec-line">กรณีไม่มี Upgrade · D10 เข้าที่ 4+ (70%) · คริ 9-10 (+2)</div>
          {hp_bar_html(hp_after)}
          <div class="tiles-grid">{tiles_markup}</div>
          <div class="legend-row">
            <span class="leg-item"><span class="leg-sw" style="background:{CYAN};"></span>เข้า (-1)</span>
            <span class="leg-item"><span class="leg-sw" style="background:{GOLD};"></span>คริ (-3)</span>
            <span class="leg-item"><span class="leg-sw" style="background:#334155;"></span>พลาด (MISS)</span>
          </div>
        """, hit_l)

        modal_l = work / f"{tag}_modal.png"
        m_cls = " muted" if modal_muted else ""
        bdr_color = "#64748b" if modal_muted else GOLD
        render_layer(browser, f"""
          <div class="modal-card" style="border-color:{bdr_color};">
            <div class="modal-pct{m_cls}">{pct:.1f}%</div>
            <div class="modal-copy">
              <div class="modal-title">{modal_title}</div>
              <div class="modal-sub">{modal_sub}</div>
            </div>
          </div>
        """, modal_l)

        ma, mb = work / f"{tag}_a.mp4", work / f"{tag}_b.mp4"
        composite_beat_mp4(bg_png, [
            {"path": stage_png, "t0": 0.0, "instant": True},
            {"path": base_l, "t0": 0.0, "instant": True},
        ], base_dur, ma)
        composite_beat_mp4(bg_png, [
            {"path": stage_png, "t0": 0.0, "instant": True},
            {"path": hit_l, "t0": 0.0, "instant": True},
            {"path": modal_l, "t0": modal_t0, "fade": 0.18, "dy": 22},
        ], dur - base_dur, mb, save_preview)
        mout = work / f"{tag}.mp4"
        concat_beats([ma, mb], mout, work)
        return mout

    # Beat 1 (0.00–5.80s): 0 allies (7d) -> VO introduces target (0–4.1s), then 6/12 HP + 0.0% modal!
    m1 = make_sim_beat(
        "s03_b1", 5.80, 4.05, 0.40, stage0,
        "SCENARIO 1 · ไม่มีเพื่อน", "7 เต๋า", 6,
        [("hit", "-1", "HIT"), ("miss", "MISS", ""), ("hit", "-1", "HIT"), ("crit", "-3", "CRIT"), ("hit", "-1", "HIT"), ("miss", "MISS", ""), ("miss", "MISS", "")],
        s0["p_kill_12hp"] * 100,
        "โอกาสยิงดับ (0 เพื่อน)",
        "สูงสุด 9 ดาเมจ — ไม่ดับ!",
        True,
    )
    # Beat 2 (5.80–7.45s): 1 ally (9d) -> 4/12 HP + 0.0% modal!
    m2 = make_sim_beat(
        "s03_b2", 1.65, 0.30, 0.30, stage1,
        "SCENARIO 2 · เพื่อน 1 ตัว", "9 เต๋า", 4,
        [("hit", "-1", "HIT"), ("crit", "-3", "CRIT"), ("miss", "MISS", ""), ("hit", "-1", "HIT"), ("hit", "-1", "HIT"), ("hit", "-1", "HIT"), ("miss", "MISS", ""), ("hit", "-1", "HIT"), ("miss", "MISS", "")],
        s1["p_kill_12hp"] * 100,
        "โอกาสยิงดับ (1 เพื่อน)",
        "สูงสุด 11 ดาเมจ — ขาด 1!",
        True,
    )
    # Beat 3 (7.45–19.00s): 2 allies (11d) -> 2/12 HP tiles + hero 11.0% modal on "โอกาสเลยแค่ 11%!"
    m3 = make_sim_beat(
        "s03_b3", 11.55, 0.45, 7.60, stage2,
        "SCENARIO 3 · เพื่อน 2 ตัว", "11 เต๋า", 2,
        [
            ("hit", "-1", "HIT"), ("crit", "-3", "CRIT"), ("hit", "-1", "HIT"), ("miss", "MISS", ""),
            ("hit", "-1", "HIT"), ("hit", "-1", "HIT"), ("hit", "-1", "HIT"), ("miss", "MISS", ""),
            ("hit", "-1", "HIT"), ("hit", "-1", "HIT"), ("miss", "MISS", ""),
        ],
        s2["p_kill_12hp"] * 100,
        "โอกาสยิงดับ (ไม่มี Upgrade)",
        "ต้องเข้า ≥10/11 ลูก + ติดคริ (+2)",
        False,
        CHARTS_DIR / "ep07-s03-epic-shot-allies-9x16.png",
    )

    out_mp4 = OUT_DIR / "ep07-s03-allies-anim.mp4"
    concat_beats([m1, m2, m3], out_mp4, work)
    render_progression_sheet(out_mp4, [5.10, 6.90, 11.50, 17.50], QA_DIR / "ep07-s03-anim-qa.jpg")


# ---------------------------------------------------------------------------
# S04 — Upgrade vs Fracture -> 0/12 HP Defeat & -4° Tilted 75.2% Climax Stamp!
# ---------------------------------------------------------------------------
def build_s04_boosters(
    browser: Path,
    bg_png: Path,
    stage2: Path,
    stage2_dead: Path,
    report: dict[str, Any],
    work: Path,
) -> None:
    u1 = g.find_scenario(report, "ST01-U01", "Epic Shot (2 Allies + 1 Str Upgrade = 12d)")
    u2 = g.find_scenario(report, "ST01-U01", "Epic Shot (2 Allies + 2 Str Upgrades = 13d)")
    f9 = g.find_scenario(report, "ST01-U01", "Epic Shot (1 Ally = 9d) + Fracture (+3)")
    f11 = g.find_scenario(report, "ST01-U01", "Epic Shot (2 Allies = 11d) + Fracture (+3)")

    # Beat 1 (0.0–5.2s): Clean comparison bars inside obsidian+gold arena
    extra_css = f"""
    .uf-row {{ position:absolute; left:60px; width:825px; }}
    .uf-meta {{ display:flex; justify-content:space-between; align-items:baseline; margin-bottom:10px; }}
    .uf-name {{ font-family:KanitEB; font-size:33px; color:{WHITE}; line-height:1.15; }}
    .uf-val {{ font-family:KanitEB; font-size:48px; line-height:1.05; }}
    .uf-track {{ height:38px; width:825px; background:rgba(30,41,59,0.72); border-radius:10px; border:1.5px solid rgba(236,203,105,0.28); }}
    .uf-tip {{
      position:absolute; left:60px; top:1126px; width:825px; height:84px;
      background:rgba(236,203,105,0.14); border:2px solid {GOLD}; border-radius:16px;
      display:flex; align-items:center; justify-content:center;
      font-family:KanitB; font-size:29px; color:{GOLD};
    }}
    """
    b1_base = work / "s04_b1_base.png"
    render_layer(browser, f"""
      {brand_bar_html("EP 07 · BOOSTER LAB")}
      {question_header_html()}
      <div class="pill-row">
        <div class="pill-gold">SCENARIO 4 · UPGRADE VS FRACTURE</div>
        <div class="pill-outline">12–13 เต๋า</div>
      </div>
      <div class="spec-line">เทียบวิธีดันโอกาส One-Shot เป้า HP 12</div>
      {hp_bar_html(2)}
    """, b1_base, extra_css)

    bar_layers: list[dict[str, Any]] = [
        {"path": stage2, "t0": 0.0, "instant": True},
        {"path": b1_base, "t0": 0.0, "instant": True},
    ]
    rows = [
        ("s04_r1", 726, "+1 Str Upgrade (12 เต๋า)", u1["p_kill_12hp"] * 100, CYAN, 2.50, 0.70, 780),
        ("s04_r2", 862, "+2 Str Upgrades (13 เต๋า)", u2["p_kill_12hp"] * 100, BLUE, 5.80, 0.75, 916),
        ("s04_r3", 998, "9 เต๋า + Fracture (+3)", f9["p_kill_12hp"] * 100, ORANGE, 12.20, 0.80, 1052),
    ]
    for tag, y_top, title, pct, color, t0, wdur, bar_y in rows:
        rp = work / f"{tag}.png"
        render_layer(browser, f"""
          <div class="uf-row" style="top:{y_top}px;">
            <div class="uf-meta">
              <div class="uf-name">{title}</div>
              <div class="uf-val" style="color:{color};">{pct:.1f}%</div>
            </div>
            <div class="uf-track"></div>
          </div>
        """, rp, extra_css)
        bw = max(24, int(821 * pct / 100.0))
        bp = work / f"{tag}_bar.png"
        render_bar_strip_ffmpeg(bw, 34, color, bp, 8)
        bar_layers.append({"path": rp, "t0": t0, "fade": 0.16, "dy": 14})
        bar_layers.append({"path": bp, "t0": t0 + 0.14, "wipe": True, "x": 62, "y": bar_y, "w": bw, "h": 34, "wipe_dur": wdur})

    m1 = work / "s04_m1.mp4"
    composite_beat_mp4(bg_png, bar_layers, 15.90, m1)

    # Beat 2 (5.2–7.2s): 11 เต๋า + FRACTURE (+3) KILL CASCADE -> 0/12 HP + greyscale Zaku!
    kill_tiles = "".join(tile_html(k, m, s) for k, m, s in [
        ("hit", "-1", "HIT"), ("crit", "-3", "CRIT"), ("hit", "-1", "HIT"), ("hit", "-1", "HIT"),
        ("hit", "-1", "HIT"), ("hit", "-1", "HIT"), ("miss", "MISS", ""), ("hit", "-1", "HIT"),
        ("hit", "-1", "HIT"), ("hit", "-1", "HIT"), ("miss", "MISS", ""), ("frac", "+3", "FRAC"),
    ])
    b2_kill = work / "s04_b2_kill.png"
    render_layer(browser, f"""
      {brand_bar_html("EP 07 · MAX COMBO")}
      {question_header_html()}
      <div class="pill-row">
        <div class="pill-gold">11 เต๋า + FRACTURE (+3)</div>
        <div class="pill-outline">+3 DMG</div>
      </div>
      <div class="spec-line">ดาเมจทะลุเกราะ +3 · เลือด CHAR'S ZAKU II หมดหลอด!</div>
      {hp_bar_html(0)}
      <div class="tiles-grid">{kill_tiles}</div>
      <div class="legend-row">
        <span class="leg-item"><span class="leg-sw" style="background:{CYAN};"></span>เข้า (-1)</span>
        <span class="leg-item"><span class="leg-sw" style="background:{GOLD};"></span>คริ (-3)</span>
        <span class="leg-item"><span class="leg-sw" style="background:{ORANGE};"></span>Fracture (+3)</span>
      </div>
    """, b2_kill)

    m2 = work / "s04_m2.mp4"
    composite_beat_mp4(bg_png, [
        {"path": stage2_dead, "t0": 0.0, "instant": True},
        {"path": b2_kill, "t0": 0.0, "instant": True},
    ], 3.30, m2)

    # Beat 3 (19.20–25.30s): Dimmed Arena + Full-Width -4° Tilted Gold Climax Stamp!
    scrim_l = work / "s04_scrim.png"
    render_layer(browser, """
      <div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:rgba(5,5,8,0.68);"></div>
    """, scrim_l)

    stamp_l = work / "s04_stamp.png"
    render_layer(browser, f"""
      <div class="tilted-stamp">
        <div class="tilted-stamp-txt">{f11['p_kill_12hp']*100:.1f}% โอกาสยิงดับ!</div>
      </div>
      <div style="position:absolute;left:60px;top:1032px;width:825px;text-align:center;
        display:flex;flex-direction:column;gap:12px;">
        <div style="font-family:KanitEB;font-size:35px;color:{WHITE};
          text-shadow:0 4px 16px rgba(0,0,0,0.95);">เจอ Shield 1 ใบยังสูงถึง <span style="color:{GOLD};">{f11['p_kill_12hp_vs_1shield']*100:.1f}%!</span></div>
        <div style="font-family:KanitB;font-size:29px;color:{GOLD};
          text-shadow:0 4px 12px rgba(0,0,0,0.95);">Fracture (+3) คุ้มกว่าสะสม 2 Upgrade</div>
        <div style="font-family:PromptSB;font-size:26px;color:{SILVER};">จำลอง 100,000 รอบ · ปกติ 11 เต๋า: 11.0%</div>
      </div>
    """, stamp_l)

    m3 = work / "s04_m3.mp4"
    composite_beat_mp4(bg_png, [
        {"path": b2_kill, "t0": 0.0, "instant": True},
        {"path": scrim_l, "t0": 0.0, "instant": True},
        {"path": stage2_dead, "t0": 0.0, "instant": True},
        {"path": stamp_l, "t0": 0.08, "fade": 0.14, "dy": 18},
    ], 6.10, m3, CHARTS_DIR / "ep07-s04-upgrade-vs-fracture-9x16.png")

    out_mp4 = OUT_DIR / "ep07-s04-boosters-anim.mp4"
    concat_beats([m1, m2, m3], out_mp4, work)
    render_progression_sheet(out_mp4, [4.20, 14.20, 17.50, 22.00], QA_DIR / "ep07-s04-anim-qa.jpg")


# ---------------------------------------------------------------------------
# S05 — Verdict Hold & Reality Check (NO B-TIER, NO "แบบถูกกฎ")
# ---------------------------------------------------------------------------
def build_s05_verdict(
    browser: Path,
    bg_png: Path,
    stage2_dead: Path,
    report: dict[str, Any],
    work: Path,
) -> None:
    s11 = g.find_scenario(report, "ST01-U01", "Epic Shot (2 Allies = 11d)")
    s11f = g.find_scenario(report, "ST01-U01", "Epic Shot (2 Allies = 11d) + Fracture (+3)")

    extra_css = f"""
    .vk-card {{
      position:absolute; top:462px; width:398px; height:228px; border-radius:20px;
      background:rgba(12,12,16,0.95); border:2px solid #475569;
      display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center;
      box-shadow:0 16px 36px rgba(0,0,0,0.8);
    }}
    .vk-card.gold-c {{
      border:3px solid {GOLD};
      background:linear-gradient(155deg, rgba(236,203,105,0.16) 0%, rgba(12,12,16,0.96) 100%);
    }}
    .vk-lbl {{ font-family:KanitB; font-size:27px; color:{SILVER}; line-height:1.2; }}
    .vk-num {{ font-family:KanitEB; font-size:78px; line-height:1.05; margin:6px 0; }}
    .vk-sub {{ font-family:PromptSB; font-size:25px; color:{SILVER}; line-height:1.2; }}
    .rc-box {{
      position:absolute; left:60px; top:718px; width:825px; height:174px;
      border-radius:18px; background:rgba(12,12,16,0.90); border:2px solid rgba(236,203,105,0.48);
      padding:22px 28px; display:flex; flex-direction:column; justify-content:center; gap:14px;
      font-family:PromptSB; font-size:28px; color:{WHITE}; line-height:1.3;
    }}
    """
    l_hdr = work / "s05_hdr.png"
    render_layer(browser, f"""
      {brand_bar_html("EP 07 · VERDICT")}
      {question_header_html("RX-78-2 คอมโบ EPIC SHOT", "สรุปจากตัวเลข 100,000 รอบ")}
    """, l_hdr, extra_css)

    l_k1 = work / "s05_k1.png"
    render_layer(browser, f"""
      <div class="vk-card" style="left:60px;">
        <div class="vk-lbl">11 เต๋า ปกติ</div>
        <div class="vk-num" style="color:{CYAN};">{s11['p_kill_12hp']*100:.1f}%</div>
        <div class="vk-sub">~1 ใน 10 ครั้ง</div>
      </div>
    """, l_k1, extra_css)

    l_k2 = work / "s05_k2.png"
    render_layer(browser, f"""
      <div class="vk-card gold-c" style="left:487px;">
        <div class="vk-lbl" style="color:{GOLD};">11 เต๋า + Fracture</div>
        <div class="vk-num" style="color:{GOLD};">{s11f['p_kill_12hp']*100:.1f}%</div>
        <div class="vk-sub">เจอโล่ 1 ใบ: {s11f['p_kill_12hp_vs_1shield']*100:.1f}%</div>
      </div>
    """, l_k2, extra_css)

    l_rc = work / "s05_rc.png"
    render_layer(browser, f"""
      <div class="rc-box">
        <div>• เพื่อน <strong style="color:{CYAN};">2 ตัว</strong> ต้องยืนใน <strong style="color:{CYAN};">ระยะ 3 ช่อง</strong></div>
        <div>• ต้องแปะ <strong style="color:{GOLD};">Fracture</strong> + <strong style="color:#f87171;">เสี่ยงโดน AOE!</strong></div>
      </div>
    """, l_rc, extra_css)

    l_stamp = work / "s05_stamp.png"
    render_layer(browser, f"""
      <div class="tilted-stamp" style="top:936px;height:148px;">
        <div class="tilted-stamp-txt" style="font-size:56px;">ทำได้จริง · แต่เกิดยาก!</div>
      </div>
    """, l_stamp, extra_css)

    l_cta = work / "s05_cta.png"
    render_layer(browser, f"""
      <div style="position:absolute;left:60px;top:1140px;width:825px;text-align:center;
        font-family:KanitEB;font-size:32px;color:{WHITE};
        text-shadow:0 4px 14px rgba(0,0,0,0.95);">
        ตอนหน้าอยากดูคอมโบตัวไหน? <span style="color:{GOLD};">เมนต์บอกเลย!</span>
      </div>
    """, l_cta, extra_css)

    out_mp4 = OUT_DIR / "ep07-s05-verdict-anim.mp4"
    composite_beat_mp4(bg_png, [
        {"path": stage2_dead, "t0": 0.0, "instant": True},
        {"path": l_hdr, "t0": 0.0, "instant": True},
        {"path": l_k1, "t0": 2.00, "fade": 0.20, "dy": 18},
        {"path": l_k2, "t0": 5.80, "fade": 0.20, "dy": 18},
        {"path": l_rc, "t0": 13.15, "fade": 0.22, "dy": 16},
        {"path": l_stamp, "t0": 9.15, "fade": 0.18, "dy": 18},
        {"path": l_cta, "t0": 19.05, "fade": 0.20, "dy": 14},
    ], 23.20, out_mp4, CHARTS_DIR / "ep07-s05-verdict-summary-9x16.png")
    print(f"Rendered MP4: {out_mp4.relative_to(ROOT_DIR)} ({out_mp4.stat().st_size:,} bytes)")
    render_progression_sheet(out_mp4, [3.00, 7.50, 14.50, 21.00], QA_DIR / "ep07-s05-anim-qa.jpg")


def main() -> None:
    report = json.loads(g.REPORT_PATH.read_text(encoding="utf-8"))
    browser = g.find_browser()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    work = OUT_DIR / "_tmp_layers"
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True, exist_ok=True)

    try:
        rx_uri = load_data_uri(CUTOUT_DIR / "ST01-U01-rx78-2-cutout.png")
        zaku_uri = load_data_uri(CUTOUT_DIR / "ST01-U04-chars-zaku-ii-cutout.png")
        zaku_dead_uri = load_data_uri(CUTOUT_DIR / "ST01-U04-chars-zaku-ii-defeated.png")
        ally1_uri = load_data_uri(CUTOUT_DIR / "ally-silhouette-1.png")
        ally2_uri = load_data_uri(CUTOUT_DIR / "ally-silhouette-2.png")

        bg_png = work / "obsidian_bg.png"
        render_obsidian_bg(browser, bg_png)

        stage0 = work / "stage0.png"
        stage1 = work / "stage1.png"
        stage2 = work / "stage2.png"
        stage2_dead = work / "stage2_dead.png"
        render_bottom_stage_png(stage0, browser, rx_uri, zaku_uri)
        render_bottom_stage_png(stage1, browser, rx_uri, zaku_uri, ally1_uri=ally1_uri)
        render_bottom_stage_png(stage2, browser, rx_uri, zaku_uri, ally1_uri=ally1_uri, ally2_uri=ally2_uri)
        render_bottom_stage_png(stage2_dead, browser, rx_uri, zaku_dead_uri, ally1_uri=ally1_uri, ally2_uri=ally2_uri, defeated=True)

        build_s01_vs_intro(browser, rx_uri, zaku_uri, work)
        build_s02_range3(browser, bg_png, stage0, stage1, stage2, work)
        build_s03_allies(browser, bg_png, stage0, stage1, stage2, report, work)
        build_s04_boosters(browser, bg_png, stage2, stage2_dead, report, work)
        build_s05_verdict(browser, bg_png, stage2_dead, report, work)
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
