"""
Gundam Assemble — Swiss-Minimalist Editorial Motion Pilot V2 ($0 Local)
=======================================================================
Upgrades V1 (`PILOT-Editorial-Unicorn.mp4`) with true After-Effects-grade smoothness:
  - GPU sub-pixel HTML5/CSS/SVG/JS deterministic timeline rendered via Edge CDP (`render_html_video_cdp.mjs`)
  - 2-subframe 180-degree shutter motion blur via FFmpeg `tmix`
  - Real easing curves (`expoOut`, `quintOut`, `quartInOut`, `backOutSubtle`)
  - 5 distinct kinetic beat transitions with velocity-coupled SVG directional blur (`#blur-x`, `#blur-y`)
      B01 -> B02: Upward Whip-Slide
      B02 -> B03: Scale-Punch Polarity Slam + crisp 2-frame flash
      B03 -> B04: Horizontal Whip-Pan (R -> L)
      B04 -> B05: Editorial Curtain Drop
      B05 -> B06: Horizontal Whip-Pan (L -> R)
  - Distinct camera/crop choreography across all 6 beats (wide, close-up bust, rim, color saber, monolith, left-profile climax)
  - Kinetic baseline mask-up Thai typography + `clip-path` wipes + live `stroke-dashoffset` CAD drawing
  - Zero Pillow `ImageDraw` / `draw.text()` (100% HarfBuzz/Chromium `@font-face`)
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

import imageio_ffmpeg

ROOT_DIR = Path(__file__).resolve().parents[1]
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
FPS = 30
SUBFRAMES = 1
WORKERS = 6
BEAT_PAD = 0.08  # tighter, snappier pacing than V1 (0.14s)

FONTS_DIR = ROOT_DIR / "assets" / "fonts"
CUTOUT_DIR = ROOT_DIR / "assets" / "miniature-references" / "cutouts"
AUDIO_DIR = ROOT_DIR / "assets" / "audio" / "pilot_unicorn_paxa_scenes"
TIMINGS_PATH = AUDIO_DIR / "vo_timings.json"

BGM_PATH = ROOT_DIR / "assets" / "audio" / "ep02_scenes" / "invideo_ready" / "ep02_lofi_bgm.wav"
SFX_IMPACT = ROOT_DIR / "assets" / "audio" / "ep02_v2_scenes" / "invideo_ready" / "sfx_impact.wav"
SFX_WHOOSH = ROOT_DIR / "assets" / "audio" / "ep02_v2_scenes" / "invideo_ready" / "sfx_whoosh.wav"
SFX_POP = ROOT_DIR / "assets" / "audio" / "ep02_v2_scenes" / "invideo_ready" / "sfx_pop.wav"

PILOT_DIR = ROOT_DIR / "canva" / "Gundam Assemble" / "PILOT-Editorial"
QA_DIR = PILOT_DIR / "qa"
HTML_OUT = PILOT_DIR / "pilot-editorial-v2.html"
MP4_OUT = PILOT_DIR / "PILOT-Editorial-Unicorn-V2.mp4"
CDP_SCRIPT = ROOT_DIR / "scripts" / "render_html_video_cdp.mjs"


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


def pick_pause_time(pauses: list[dict[str, float]], target_frac: float, dur: float, min_t: float, max_t: float) -> float:
    target = dur * target_frac
    cands = [float(p["end"]) for p in pauses if min_t <= float(p["end"]) <= max_t]
    if cands:
        return min(cands, key=lambda x: abs(x - target))
    return max(min_t, min(max_t, target))


def barcode_rects_svg(color: str = "#141414") -> str:
    bars = [2, 1, 3, 1, 1, 2, 4, 1, 2, 2, 1, 3, 1, 1, 2, 3, 2, 1, 1, 4, 1, 2, 1, 3, 1, 2, 2, 1, 3, 1, 2]
    x = 0
    rects = []
    for i, bw in enumerate(bars):
        px = bw * 3
        if i % 2 == 0:
            rects.append(f'<rect x="{x}" y="0" width="{px}" height="42" fill="{color}"/>')
        x += px + 2
    return f'<svg width="286" height="42" viewBox="0 0 {x} 42" xmlns="http://www.w3.org/2000/svg">{"".join(rects)}</svg>'


def asterisk_svg(color: str, size: int = 108) -> str:
    return f"""<svg width="{size}" height="{size}" viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
      <g transform="translate(60,60)" stroke="{color}" stroke-width="19" stroke-linecap="butt">
        <line x1="0" y1="-48" x2="0" y2="48"/>
        <line x1="-41.5" y1="-24" x2="41.5" y2="24"/>
        <line x1="41.5" y1="-24" x2="-41.5" y2="24"/>
      </g>
    </svg>"""


def build_html(cfg: dict[str, Any]) -> str:
    kanit_eb = (FONTS_DIR / "Kanit-ExtraBold.ttf").resolve().as_uri()
    kanit_b = (FONTS_DIR / "Kanit-Bold.ttf").resolve().as_uri()
    prompt_sb = (FONTS_DIR / "Prompt-SemiBold.ttf").resolve().as_uri()
    img_color = (CUTOUT_DIR / "EX01-U01-unicorn-color.png").resolve().as_uri()
    img_bw = (CUTOUT_DIR / "EX01-U01-unicorn-bw.png").resolve().as_uri()
    img_rim = (CUTOUT_DIR / "EX01-U01-unicorn-rim.png").resolve().as_uri()

    cfg_json = json.dumps(cfg, ensure_ascii=False)
    bc_svg = barcode_rects_svg("#141414")
    star_blk = asterisk_svg("#111111", 104)
    star_wht = asterisk_svg("#FFFFFF", 100)

    return f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8" />
<style>
  @font-face {{
    font-family: 'KanitEB';
    src: url('{kanit_eb}') format('truetype');
    font-weight: 800;
    font-style: normal;
  }}
  @font-face {{
    font-family: 'KanitB';
    src: url('{kanit_b}') format('truetype');
    font-weight: 700;
    font-style: normal;
  }}
  @font-face {{
    font-family: 'PromptSB';
    src: url('{prompt_sb}') format('truetype');
    font-weight: 600;
    font-style: normal;
  }}

  :root {{
    --red: #C8231B;
    --ink: #111111;
    --paper-hi: #EFEFEF;
    --paper-mid: #D6D6D6;
    --paper-lo: #BCBCBC;
    --black: #000000;
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px; height: 1920px; overflow: hidden;
    background: #000;
    font-family: 'PromptSB', sans-serif;
    -webkit-font-smoothing: antialiased;
    text-rendering: geometricPrecision;
  }}

  #stage {{
    position: relative; width: 1080px; height: 1920px; overflow: hidden;
    background: #000;
  }}

  .scene {{
    position: absolute; inset: 0; width: 1080px; height: 1920px;
    overflow: hidden;
    transform-origin: 50% 50%;
    will-change: transform, clip-path, filter;
    backface-visibility: hidden;
  }}

  .cam {{
    position: absolute; inset: 0; width: 1080px; height: 1920px;
    transform-origin: 50% 52%;
    will-change: transform;
  }}

  /* Polarity Surfaces */
  .paper-bg {{
    position: absolute; inset: 0;
    background: radial-gradient(circle at 48% 42%, var(--paper-hi) 0%, var(--paper-mid) 56%, var(--paper-lo) 100%);
  }}
  .paper-vig {{
    position: absolute; inset: 0; pointer-events: none;
    background:
      linear-gradient(90deg, rgba(0,0,0,0.22) 0%, rgba(0,0,0,0) 14%, rgba(0,0,0,0) 86%, rgba(0,0,0,0.22) 100%),
      linear-gradient(180deg, rgba(0,0,0,0.14) 0%, rgba(0,0,0,0) 12%, rgba(0,0,0,0) 88%, rgba(0,0,0,0.20) 100%);
  }}
  .void-bg {{ position: absolute; inset: 0; background: #000000; }}

  /* Typography */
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
    line-height: 1.12;
    letter-spacing: -0.025em;
  }}

  /* Kinetic baseline mask reveal */
  .mask-line {{
    overflow: hidden;
    display: block;
    padding-top: 8px;
    padding-bottom: 10px;
    margin-top: -8px;
    margin-bottom: -10px;
  }}
  .mask-inner {{
    display: block;
    will-change: transform;
  }}

  /* Cutouts */
  .unit {{
    position: absolute;
    pointer-events: none;
    will-change: transform, opacity;
    transform-origin: 50% 62%;
    user-select: none;
    -webkit-user-drag: none;
  }}

  /* Giant 2.5D Parallax strips */
  .para-strip {{
    position: absolute; left: 0; white-space: nowrap;
    font-family: 'KanitEB', sans-serif;
    letter-spacing: -0.03em;
    will-change: transform;
    pointer-events: none;
    line-height: 1;
  }}

  /* Flash overlay for polarity slam */
  #flash {{
    position: absolute; inset: 0;
    pointer-events: none;
    opacity: 0;
    z-index: 90;
    background: #FFFFFF;
  }}
</style>
</head>
<body>
<!-- Hidden SVG directional motion-blur filters (updated dynamically per frame in seek()) -->
<svg width="0" height="0" style="position:absolute;">
  <defs>
    <filter id="blur-x" x="-30%" y="-10%" width="160%" height="120%">
      <feGaussianBlur id="blur-x-node" in="SourceGraphic" stdDeviation="0 0" />
    </filter>
    <filter id="blur-y" x="-10%" y="-30%" width="120%" height="160%">
      <feGaussianBlur id="blur-y-node" in="SourceGraphic" stdDeviation="0 0" />
    </filter>
  </defs>
</svg>

<div id="stage">

  <!-- ===================== B01: LIGHT HOOK (Frame-0 Instant!) ===================== -->
  <section id="s1" class="scene" style="z-index:10;">
    <div class="paper-bg"></div><div class="paper-vig"></div>
    <div id="s1-cam" class="cam">
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <rect id="s1-frame" x="68" y="215" width="820" height="1565" fill="none" stroke="rgba(0,0,0,0.24)" stroke-width="1.2" stroke-dasharray="4770" stroke-dashoffset="0"/>
        <circle id="s1-red-dot" cx="965" cy="1710" r="46" fill="var(--red)"/>
        <g id="s1-circle-g" transform="translate(480 1185)">
          <circle cx="0" cy="0" r="248" fill="var(--red)"/>
        </g>
      </svg>

      <!-- Rotating dotted orbital ring -->
      <div id="s1-orbit" style="position:absolute;left:160px;top:865px;width:640px;height:640px;transform-origin:50% 50%;will-change:transform;">
        <svg width="640" height="640" viewBox="0 0 640 640">
          <circle cx="320" cy="320" r="298" fill="none" stroke="#C8231B" stroke-width="5" stroke-dasharray="4 18" stroke-linecap="round"/>
          <circle cx="320" cy="320" r="268" fill="none" stroke="rgba(17,17,17,0.34)" stroke-width="1.5"/>
          <circle cx="320" cy="22" r="8" fill="#C8231B"/>
          <circle cx="618" cy="320" r="6" fill="#111111"/>
        </svg>
      </div>

      <div class="micro" style="position:absolute;left:88px;top:234px;color:#111;">
        EX01 // RX-0 · GUNDAM ASSEMBLE<br/>
        <span style="opacity:0.65;">SCALE 1/360 · 48×42MM HEX</span>
      </div>
      <div id="s1-ep" style="position:absolute;left:804px;top:232px;width:62px;height:62px;border:1.5px solid rgba(0,0,0,0.44);border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:'KanitEB';font-size:20px;color:#111;">01</div>

      <img id="s1-unit" class="unit" src="{img_bw}" style="width:795px;left:84px;top:886px;" />

      <div style="position:absolute;left:180px;top:1716px;opacity:0.84;">{bc_svg}</div>
      <div class="micro" style="position:absolute;left:492px;top:1728px;color:#141414;font-size:13px;opacity:0.75;">UNIT DOSSIER · DESTROY</div>

      <!-- Safe-zone kinetic text -->
      <div style="position:absolute;left:86px;top:350px;width:780px;">
        <span class="mask-line"><span id="s1-t1" class="mask-inner tier-top" style="color:var(--ink);">Unicorn Gundam ไม่ได้โหดเพราะ</span></span>
        <span class="mask-line" style="margin-top:-2px;">
          <span id="s1-t2" class="mask-inner" style="display:flex;align-items:baseline;gap:14px;">
            <span class="tier-bot" style="color:var(--ink);font-size:108px;">ยิงแรง</span>
            <span id="s1-dot" style="width:24px;height:24px;border-radius:50%;background:var(--red);display:inline-block;transform:translateY(-6px);"></span>
          </span>
        </span>
        <div id="s1-rule" style="width:260px;height:7px;background:var(--red);margin-top:8px;transform-origin:0% 50%;will-change:transform;"></div>
      </div>
    </div>
  </section>

  <!-- ===================== B02: LIGHT CLOSE-UP BUST + RED SQUARE ===================== -->
  <section id="s2" class="scene" style="z-index:20;">
    <div class="paper-bg"></div><div class="paper-vig"></div>
    <div id="s2-cam" class="cam">
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <circle id="s2-arc1" cx="480" cy="220" r="460" fill="none" stroke="rgba(0,0,0,0.40)" stroke-width="1.2" stroke-dasharray="2891" stroke-dashoffset="0"/>
        <circle id="s2-arc2" cx="480" cy="1760" r="520" fill="none" stroke="rgba(0,0,0,0.40)" stroke-width="1.2" stroke-dasharray="3268" stroke-dashoffset="0"/>
        <rect id="s2-sq-out" x="210" y="708" width="540" height="540" fill="none" stroke="#C8231B" stroke-width="2.5"/>
        <rect id="s2-sq-in" x="252" y="750" width="456" height="456" fill="#C8231B"/>
        <line x1="78" y1="1540" x2="882" y2="1540" stroke="rgba(0,0,0,0.42)" stroke-width="1.2"/>
      </svg>

      <div id="s2-ntd" class="para-strip" style="top:1554px;font-size:245px;color:rgba(12,12,12,0.16);">NT-D &nbsp;&nbsp; NT-D &nbsp;&nbsp; NT-D &nbsp;&nbsp; NT-D</div>

      <div class="micro" style="position:absolute;left:86px;top:244px;color:#111;">ARCH / UC 0096 · LONDO BELL</div>
      <div id="s2-star" style="position:absolute;left:744px;top:292px;width:104px;height:104px;transform-origin:50% 50%;will-change:transform;">{star_blk}</div>

      <!-- Dramatic Close-Up Bust Crop (different scale/framing from B01!) -->
      <img id="s2-unit" class="unit" src="{img_bw}" style="width:1180px;left:-140px;top:668px;" />

      <!-- Safe-zone bottom spec bar above NT-D -->
      <div class="micro" style="position:absolute;left:86px;top:1506px;color:#111;font-size:15px;opacity:0.86;">RX-0 · DESTROY MODE · 10 VP · 14 HP · TL 3</div>

      <div style="position:absolute;left:84px;top:336px;width:780px;">
        <span class="mask-line"><span id="s2-t1" class="mask-inner tier-top" style="color:var(--ink);">แต่มันคือตัว 10 VP ที่</span></span>
        <span class="mask-line"><span id="s2-t2" class="mask-inner tier-bot" style="color:var(--red);font-size:94px;">ปิดสกิลสวน</span></span>
        <div id="s2-pill" style="display:inline-block;margin-top:14px;padding:7px 18px;background:var(--ink);color:#FFFFFF;font-family:'KanitB';font-size:27px;letter-spacing:0.06em;will-change:clip-path;">
          NEWTYPE DESTROYER · ONGOING
        </div>
      </div>
    </div>
  </section>

  <!-- ===================== B03: DARK VOID + RESPONSE LOCKED ===================== -->
  <section id="s3" class="scene" style="z-index:30;">
    <div class="void-bg"></div>
    <div id="s3-cam" class="cam">
      <div id="s3-glow" style="position:absolute;inset:0;background:radial-gradient(circle at 52% 66%, rgba(255,255,255,0.13) 0%, rgba(0,0,0,0) 48%);"></div>
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <polyline points="770,295 878,295 878,470" fill="none" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <line x1="78" y1="1756" x2="290" y2="1756" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <circle cx="848" cy="1756" r="6" fill="#C8231B"/>
      </svg>

      <div class="micro" style="position:absolute;left:420px;top:246px;color:#FFFFFF;opacity:0.86;border:1px solid rgba(255,255,255,0.35);padding:5px 14px;">DISCOVER // ABILITY 02</div>
      <div id="s3-star" style="position:absolute;left:82px;top:248px;width:100px;height:100px;transform-origin:50% 50%;will-change:transform;">{star_wht}</div>

      <div id="s3-para" class="para-strip" style="top:785px;font-size:230px;color:rgba(255,255,255,0.13);">RESPONSE &nbsp;&nbsp; RESPONSE &nbsp;&nbsp; RESPONSE</div>
      <div id="s3-strike" style="position:absolute;left:40px;top:905px;width:1000px;height:10px;background:#C8231B;transform-origin:0% 50%;will-change:transform;opacity:0.9;"></div>

      <img id="s3-unit" class="unit" src="{img_rim}" style="width:920px;left:110px;top:915px;" />

      <div style="position:absolute;left:84px;top:388px;width:790px;">
        <span class="mask-line"><span id="s3-t1" class="mask-inner tier-top" style="color:#E5E5E5;">สกิล Newtype Destroyer</span></span>
        <span class="mask-line"><span id="s3-t2" class="mask-inner tier-bot" style="color:#FFFFFF;font-size:78px;line-height:1.18;">ศัตรูกด Response</span></span>
        <span class="mask-line"><span id="s3-t3" class="mask-inner tier-bot" style="color:#FFFFFF;font-size:78px;line-height:1.18;">ไม่ได้เลย</span></span>
        <div id="s3-badge" style="display:inline-flex;align-items:center;gap:12px;margin-top:26px;padding:11px 26px;background:var(--red);color:#FFFFFF;font-family:'KanitEB';font-size:32px;letter-spacing:0.05em;box-shadow:0 12px 30px rgba(200,35,27,0.48);will-change:clip-path,transform;">
          <span>✕</span>
          <span style="text-decoration:line-through;text-decoration-thickness:3px;">RESPONSE</span>
          <span>LOCKED</span>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================== B04: DARK FULL-COLOR REVEAL ===================== -->
  <section id="s4" class="scene" style="z-index:40;">
    <div class="void-bg"></div>
    <div id="s4-cam" class="cam">
      <div id="s4-aura" style="position:absolute;inset:0;background:radial-gradient(circle at 46% 68%, rgba(200,35,27,0.42) 0%, rgba(200,35,27,0.10) 34%, rgba(0,0,0,0) 62%);transform-origin:46% 68%;will-change:transform,opacity;"></div>
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <polyline points="72,300 72,240 165,240" fill="none" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <polyline points="884,300 884,240 792,240" fill="none" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <circle id="s4-reticle" cx="480" cy="1260" r="355" fill="none" stroke="rgba(200,35,27,0.34)" stroke-width="1.8" stroke-dasharray="8 16" style="transform-origin:480px 1260px;"/>
      </svg>

      <div class="micro" style="position:absolute;left:92px;top:248px;color:#FFFFFF;opacity:0.9;">PSYCHO-FRAME // <span style="color:var(--red);">ACTIVE</span></div>
      <div class="micro" style="position:absolute;left:678px;top:248px;color:#FFFFFF;opacity:0.78;">RNG 4 · HEX</div>

      <div id="s4-para" class="para-strip" style="top:770px;font-size:218px;color:rgba(255,255,255,0.12);">BEAM MAGNUM &nbsp;&nbsp; BEAM MAGNUM &nbsp;&nbsp; BEAM MAGNUM</div>

      <img id="s4-unit" class="unit" src="{img_color}" style="width:940px;left:50px;top:882px;" />

      <div style="position:absolute;left:84px;top:336px;width:790px;">
        <span class="mask-line"><span id="s4-t1" class="mask-inner tier-top" style="color:#E5E5E5;font-size:43px;">Beam Magnum · 4 ช่อง · 8 เต๋า</span></span>
        <span class="mask-line"><span id="s4-t2" class="mask-inner tier-bot" style="color:#FFFFFF;font-size:80px;margin-top:2px;">คริแรง + บัฟเพื่อน</span></span>
        <div id="s4-rule" style="width:570px;height:8px;background:var(--red);margin-top:14px;transform-origin:0% 50%;will-change:transform;"></div>
        <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:24px;">
          <div id="s4-chip1" style="padding:9px 18px;border:1.5px solid rgba(255,255,255,0.48);background:rgba(15,15,18,0.88);font-family:'PromptSB';font-size:27px;color:#FFFFFF;will-change:transform,opacity;">
            TL 4 · คริ <span style="color:#FF5A52;">+1 ดาเมจ/Upgrade</span>
          </div>
          <div id="s4-chip2" style="padding:9px 18px;border:1.5px solid rgba(200,35,27,0.85);background:rgba(200,35,27,0.26);font-family:'PromptSB';font-size:27px;color:#FFFFFF;will-change:transform,opacity;">
            บัฟเพื่อน Rng 3
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================== B05: LIGHT BRUTALIST MONOLITH ===================== -->
  <section id="s5" class="scene" style="z-index:50;">
    <div class="paper-bg"></div><div class="paper-vig"></div>
    <div id="s5-cam" class="cam">
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <line x1="78" y1="215" x2="78" y2="1800" stroke="rgba(0,0,0,0.52)" stroke-width="1.5"/>
        <line x1="882" y1="215" x2="882" y2="415" stroke="rgba(0,0,0,0.52)" stroke-width="1.5"/>
        <line x1="480" y1="215" x2="882" y2="215" stroke="rgba(0,0,0,0.52)" stroke-width="1.5"/>
        <circle cx="842" cy="242" r="5" fill="#111"/><circle cx="858" cy="242" r="5" fill="#111"/><circle cx="874" cy="242" r="5" fill="#111"/>
      </svg>

      <!-- Rising Monolith + Perched Miniature -->
      <div id="s5-mono" style="position:absolute;inset:0;will-change:transform;">
        <svg style="position:absolute;inset:0;" width="1080" height="1920">
          <rect x="260" y="1308" width="440" height="650" fill="#0A0A0A"/>
          <polygon points="260,1308 300,1272 660,1272 700,1308" fill="#C4C4C4" stroke="#111" stroke-width="1"/>
        </svg>
        <div class="micro" style="position:absolute;left:98px;top:1244px;color:#111;font-size:14px;">ARCH / EX01-U01</div>
        <img id="s5-unit" class="unit" src="{img_bw}" style="width:595px;left:184px;top:756px;" />
      </div>

      <div style="position:absolute;left:110px;top:1816px;width:96px;height:14px;background:#111;border-radius:7px;"></div>

      <div style="position:absolute;left:98px;top:330px;width:765px;">
        <span class="mask-line"><span id="s5-t1" class="mask-inner tier-top" style="color:var(--ink);">แต่แลกด้วยราคา</span></span>
        <span class="mask-line"><span id="s5-t2" class="mask-inner tier-bot" style="color:var(--ink);font-size:86px;margin-top:2px;">10 VP · Start TL 3</span></span>
        <div style="display:flex;flex-direction:column;align-items:flex-start;gap:14px;margin-top:26px;">
          <div id="s5-p1" style="padding:10px 24px;background:var(--red);color:#FFFFFF;font-family:'PromptSB';font-size:29px;will-change:clip-path;">
            แพงที่สุดในกล่อง EX01
          </div>
          <div id="s5-p2" style="padding:10px 24px;background:var(--ink);color:#FFFFFF;font-family:'PromptSB';font-size:29px;will-change:clip-path;">
            เริ่มเดินช้ากว่าเพื่อน
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================== B06: DARK LEFT-PROFILE CLIMAX + DUAL PARALLAX ===================== -->
  <section id="s6" class="scene" style="z-index:60;">
    <div class="void-bg"></div>
    <div id="s6-cam" class="cam">
      <div style="position:absolute;inset:0;background:radial-gradient(circle at 30% 66%, rgba(200,35,27,0.44) 0%, rgba(200,35,27,0.10) 35%, rgba(0,0,0,0) 64%);"></div>
      <svg style="position:absolute;inset:0;" width="1080" height="1920">
        <line x1="650" y1="305" x2="880" y2="305" stroke="rgba(255,255,255,0.75)" stroke-width="2"/>
        <circle cx="848" cy="405" r="34" fill="rgba(255,255,255,0.16)" stroke="rgba(255,255,255,0.65)" stroke-width="2"/>
        <circle cx="848" cy="436" r="34" fill="rgba(255,255,255,0.88)"/>
      </svg>
      <div class="micro" style="position:absolute;left:735px;top:270px;color:#FFFFFF;font-size:15px;">NEXT →</div>

      <!-- Dual opposing 2.5D parallax strips -->
      <div id="s6-para1" class="para-strip" style="top:860px;font-size:224px;color:rgba(255,255,255,0.14);">RX-0 UNICORN &nbsp;&nbsp; RX-0 UNICORN &nbsp;&nbsp; RX-0 UNICORN</div>
      <div id="s6-para2" class="para-strip" style="top:1148px;font-size:224px;color:rgba(200,35,27,0.30);">DESTROY MODE &nbsp;&nbsp; DESTROY MODE &nbsp;&nbsp; DESTROY MODE</div>

      <!-- Dramatic Left-Anchored Close-Up Full-Color Hero (distinct from B04!) -->
      <img id="s6-unit" class="unit" src="{img_color}" style="width:1090px;left:-175px;top:820px;" />

      <!-- Two-phase masked swap (ZERO ghosting!) -->
      <div style="position:absolute;left:84px;top:372px;width:725px;height:290px;overflow:hidden;">
        <div id="s6-phaseA" style="position:absolute;inset:0;will-change:transform;">
          <div class="tier-top" style="color:#E5E5E5;">ตัวแบกกล่อง EX01</div>
          <div class="tier-bot" style="color:#FFFFFF;font-size:98px;margin-top:4px;">บอสตัวจริง</div>
          <div id="s6-rule" style="width:270px;height:8px;background:var(--red);margin-top:12px;transform-origin:0% 50%;will-change:transform;"></div>
        </div>
        <div id="s6-phaseB" style="position:absolute;inset:0;will-change:transform;">
          <div class="tier-top" style="color:#E5E5E5;">ตอนหน้าอยากดูตัวไหน</div>
          <div style="display:flex;align-items:baseline;gap:14px;margin-top:4px;">
            <span class="tier-bot" style="color:#FFFFFF;font-size:92px;">เมนต์บอกเลย</span>
            <span style="width:24px;height:24px;border-radius:50%;background:var(--red);display:inline-block;transform:translateY(-6px);"></span>
          </div>
          <div style="display:inline-block;margin-top:16px;padding:8px 20px;background:var(--red);color:#FFFFFF;font-family:'KanitB';font-size:27px;letter-spacing:0.04em;">
            @tk.tabletop · GUNDAM ASSEMBLE
          </div>
        </div>
      </div>
    </div>
  </section>

  <div id="flash"></div>
</div>

<script>
const CFG = {cfg_json};
window.DURATION = CFG.total_dur;

// Smooth easing curves (After-Effects Graph Editor grade)
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const prog = (t, t0, d) => clamp((t - t0) / Math.max(0.0001, d));
const lerp = (a, b, u) => a + (b - a) * u;
const expoOut = (u) => (u >= 1 ? 1 : 1 - Math.pow(2, -10 * u));
const quintOut = (u) => 1 - Math.pow(1 - u, 5);
const cubicOut = (u) => 1 - Math.pow(1 - u, 3);
const quartInOut = (u) => (u < 0.5 ? 8 * u * u * u * u : 1 - Math.pow(-2 * u + 2, 4) / 2);
const backOutSubtle = (u) => {{
  const c1 = 1.15, c3 = c1 + 1;
  return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2);
}};

// Bell curve peaking at 1.0 mid-transition for velocity-coupled motion blur
const blurBell = (t, tStart, dur) => {{
  if (t <= tStart || t >= tStart + dur) return 0;
  const u = (t - tStart) / dur;
  return Math.sin(Math.PI * u) * Math.sin(Math.PI * u);
}};

const el = (id) => document.getElementById(id);
const bxNode = el('blur-x-node');
const byNode = el('blur-y-node');
const flashEl = el('flash');

const B = CFG.starts; // [b01..b06 start times]
const D = CFG.durs;   // [b01..b06 durations]
const C = CFG.cues;   // mid-beat cue offsets

const s1 = el('s1'), s2 = el('s2'), s3 = el('s3'), s4 = el('s4'), s5 = el('s5'), s6 = el('s6');

function resetBlur() {{
  bxNode.setAttribute('stdDeviation', '0 0');
  byNode.setAttribute('stdDeviation', '0 0');
}}

window.seek = function(t) {{
  t = clamp(t, 0, CFG.total_dur);
  resetBlur();
  flashEl.style.opacity = '0';

  // Transition windows (overlap around cut point)
  const T12 = [B[1] - 0.14, 0.28]; // Upward whip-slide
  const T23 = [B[2] - 0.11, 0.22]; // Scale-punch polarity slam
  const T34 = [B[3] - 0.14, 0.28]; // Horizontal whip-pan R -> L
  const T45 = [B[4] - 0.08, 0.28]; // Editorial curtain drop
  const T56 = [B[5] - 0.14, 0.28]; // Horizontal whip-pan L -> R

  // Visibility defaults
  const show = (node, vis) => {{ node.style.visibility = vis ? 'visible' : 'hidden'; }};
  show(s1, t < T12[0] + T12[1] + 0.02);
  show(s2, t >= T12[0] - 0.02 && t < T23[0] + T23[1] + 0.02);
  show(s3, t >= B[2] - 0.02 && t < T34[0] + T34[1] + 0.02);
  show(s4, t >= T34[0] - 0.02 && t < T45[0] + T45[1] + 0.02);
  show(s5, t >= T45[0] - 0.02 && t < T56[0] + T56[1] + 0.02);
  show(s6, t >= T56[0] - 0.02);

  // ---------------- B01: LIGHT HOOK (Frame-0 instant readability!) ----------------
  if (s1.style.visibility === 'visible') {{
    const lt = t;
    const settle = expoOut(prog(lt, 0, 0.50));
    const push = prog(lt, 0, D[0]);
    const camS = lerp(1.06, 1.0, settle) * lerp(1.0, 1.032, push);
    el('s1-cam').style.transform = `scale(${{camS.toFixed(5)}})`;

    const cirS = lerp(0.86, 1.0, expoOut(prog(lt, 0, 0.55)));
    el('s1-circle-g').setAttribute('transform', `translate(480 1185) scale(${{cirS.toFixed(4)}})`);
    el('s1-orbit').style.transform = `rotate(${{(lt * 16).toFixed(3)}}deg)`;
    el('s1-frame').setAttribute('stroke-dashoffset', (4770 * (1 - expoOut(prog(lt, 0, 0.72)))).toFixed(1));

    const ux = lerp(52, -16, expoOut(prog(lt, 0, 0.60))) - lt * 6;
    el('s1-unit').style.transform = `translate3d(${{ux.toFixed(2)}}px, ${{(lerp(18, 0, settle)).toFixed(2)}}px, 0)`;

    // Frame-0 text already legible (~95% settled at t=0), snaps cleanly to 0px
    el('s1-t1').style.transform = `translate3d(0, ${{(lerp(6, 0, expoOut(prog(lt, 0, 0.22)))).toFixed(2)}}%, 0)`;
    el('s1-t2').style.transform = `translate3d(0, ${{(lerp(6, 0, expoOut(prog(lt, 0, 0.26)))).toFixed(2)}}%, 0)`;
    el('s1-dot').style.transform = `translateY(-6px) scale(${{lerp(0.6, 1.0, backOutSubtle(prog(lt, 0.08, 0.32))).toFixed(3)}})`;
    el('s1-rule').style.transform = `scaleX(${{expoOut(prog(lt, 0.12, 0.48)).toFixed(4)}})`;

    // Whip-slide OUT upward into B02
    const w12 = quartInOut(prog(t, T12[0], T12[1]));
    s1.style.transform = `translate3d(0, ${{(lerp(0, -1920, w12)).toFixed(2)}}px, 0)`;
    if (w12 > 0 && w12 < 1) {{
      const bv = blurBell(t, T12[0], T12[1]) * 20;
      byNode.setAttribute('stdDeviation', `0 ${{bv.toFixed(2)}}`);
      s1.style.filter = 'url(#blur-y)';
    }} else {{
      s1.style.filter = 'none';
    }}
  }}

  // ---------------- B02: LIGHT CLOSE-UP BUST ----------------
  if (s2.style.visibility === 'visible') {{
    const lt = Math.max(0, t - B[1] + 0.14);
    const drift = prog(t, B[1], D[1]);
    const scaleIn = lerp(1.06, 1.0, expoOut(prog(lt, 0, 0.45))) * lerp(1.0, 1.03, drift);
    el('s2-cam').style.transform = `scale(${{scaleIn.toFixed(5)}})`;

    el('s2-arc1').setAttribute('stroke-dashoffset', (2891 * (1 - expoOut(prog(lt, 0, 0.65)))).toFixed(1));
    el('s2-arc2').setAttribute('stroke-dashoffset', (3268 * (1 - expoOut(prog(lt, 0, 0.72)))).toFixed(1));
    el('s2-star').style.transform = `rotate(${{(lt * 48).toFixed(2)}}deg)`;
    el('s2-ntd').style.transform = `translate3d(${{(-80 - lt * 78).toFixed(2)}}px, 0, 0)`;

    const uScale = lerp(1.06, 0.96, cubicOut(prog(lt, 0, D[1] + 0.2)));
    const uY = lerp(52, -10, expoOut(prog(lt, 0, 0.55)));
    el('s2-unit').style.transform = `translate3d(0, ${{uY.toFixed(2)}}px, 0) scale(${{uScale.toFixed(4)}})`;

    el('s2-t1').style.transform = `translate3d(0, ${{lerp(115, 0, expoOut(prog(lt, 0.06, 0.34))).toFixed(2)}}%, 0)`;
    el('s2-t2').style.transform = `translate3d(0, ${{lerp(115, 0, expoOut(prog(lt, 0.13, 0.38))).toFixed(2)}}%, 0)`;
    const pW = expoOut(prog(lt, 0.26, 0.34));
    el('s2-pill').style.clipPath = `inset(0 ${{((1 - pW) * 100).toFixed(2)}}% 0 0)`;

    // Transition IN from B01 (whip-slide up) & OUT to B03 (scale punch slam)
    const w12 = quartInOut(prog(t, T12[0], T12[1]));
    const p23 = prog(t, T23[0], 0.11);
    const outScale = lerp(1.0, 1.18, Math.pow(p23, 2.2));
    s2.style.transform = `translate3d(0, ${{(lerp(1920, 0, w12)).toFixed(2)}}px, 0) scale(${{outScale.toFixed(4)}})`;
    if (w12 > 0 && w12 < 1) {{
      s2.style.filter = 'url(#blur-y)';
    }} else {{
      s2.style.filter = 'none';
    }}
  }}

  // Polarity Slam flash right on B02 -> B03 cut
  if (t >= B[2] - 0.035 && t <= B[2] + 0.09) {{
    const fu = t < B[2] ? prog(t, B[2] - 0.035, 0.035) : (1 - prog(t, B[2], 0.09));
    flashEl.style.background = t < B[2] + 0.01 ? '#C8231B' : '#FFFFFF';
    flashEl.style.opacity = (fu * 0.55).toFixed(3);
  }}

  // ---------------- B03: DARK VOID + RESPONSE LOCKED ----------------
  if (s3.style.visibility === 'visible') {{
    const lt = Math.max(0, t - B[2]);
    const push = prog(lt, 0, D[2]);
    const punch = blurBell(lt, C.b03_badge_t, 0.18) * 0.028;
    const camS = lerp(1.12, 1.0, expoOut(prog(lt, 0, 0.42))) + punch + push * 0.022;
    el('s3-cam').style.transform = `scale(${{camS.toFixed(5)}})`;

    el('s3-star').style.transform = `rotate(${{(lt * 52).toFixed(2)}}deg)`;
    el('s3-para').style.transform = `translate3d(${{(-720 + lt * 96).toFixed(2)}}px, 0, 0)`;

    const ux = lerp(-64, 18, expoOut(prog(lt, 0, 0.58))) + lt * 12;
    el('s3-unit').style.transform = `translate3d(${{ux.toFixed(2)}}px, 0, 0)`;

    el('s3-t1').style.transform = `translate3d(0, ${{lerp(115, 0, expoOut(prog(lt, 0.04, 0.30))).toFixed(2)}}%, 0)`;
    el('s3-t2').style.transform = `translate3d(0, ${{lerp(115, 0, expoOut(prog(lt, 0.11, 0.34))).toFixed(2)}}%, 0)`;
    el('s3-t3').style.transform = `translate3d(0, ${{lerp(115, 0, expoOut(prog(lt, 0.18, 0.36))).toFixed(2)}}%, 0)`;

    const bU = expoOut(prog(lt, C.b03_badge_t, 0.28));
    el('s3-badge').style.clipPath = `inset(0 ${{((1 - bU) * 100).toFixed(2)}}% 0 0)`;
    el('s3-badge').style.transform = `scale(${{lerp(0.92, 1.0, backOutSubtle(prog(lt, C.b03_badge_t, 0.26))).toFixed(3)}})`;
    el('s3-strike').style.transform = `scaleX(${{expoOut(prog(lt, C.b03_badge_t - 0.04, 0.26)).toFixed(4)}})`;

    // Whip-pan OUT R -> L into B04
    const w34 = quartInOut(prog(t, T34[0], T34[1]));
    s3.style.transform = `translate3d(${{(lerp(0, -1080, w34)).toFixed(2)}}px, 0, 0)`;
    if (w34 > 0 && w34 < 1) {{
      const bh = blurBell(t, T34[0], T34[1]) * 24;
      bxNode.setAttribute('stdDeviation', `${{bh.toFixed(2)}} 0`);
      s3.style.filter = 'url(#blur-x)';
    }} else {{
      s3.style.filter = 'none';
    }}
  }}

  // ---------------- B04: DARK FULL-COLOR REVEAL ----------------
  if (s4.style.visibility === 'visible') {{
    const lt = Math.max(0, t - B[3] + 0.14);
    const push = prog(t, B[3], D[3]);
    const specZoom = expoOut(prog(t - B[3], C.b04_spec_t, 0.65)) * 0.045;
    const camS = lerp(1.04, 1.0, expoOut(prog(lt, 0, 0.45))) + specZoom + push * 0.015;
    el('s4-cam').style.transform = `scale(${{camS.toFixed(5)}})`;

    el('s4-reticle').style.transform = `rotate(${{(lt * 11).toFixed(2)}}deg)`;
    const auraS = 1 + 0.08 * Math.sin(lt * 2.2);
    el('s4-aura').style.transform = `scale(${{auraS.toFixed(3)}})`;
    el('s4-para').style.transform = `translate3d(${{(-40 - lt * 108).toFixed(2)}}px, 0, 0)`;

    const ux = lerp(90, -12, expoOut(prog(lt, 0, 0.56))) - lt * 10;
    const us = lerp(1.12, 1.02, cubicOut(prog(lt, 0, D[3])));
    el('s4-unit').style.transform = `translate3d(${{ux.toFixed(2)}}px, 0, 0) scale(${{us.toFixed(4)}})`;

    el('s4-t1').style.transform = `translate3d(0, ${{lerp(115, 0, expoOut(prog(lt, 0.08, 0.30))).toFixed(2)}}%, 0)`;
    el('s4-t2').style.transform = `translate3d(0, ${{lerp(115, 0, expoOut(prog(lt, 0.15, 0.34))).toFixed(2)}}%, 0)`;
    el('s4-rule').style.transform = `scaleX(${{expoOut(prog(lt, 0.22, 0.48)).toFixed(4)}})`;

    const c1 = expoOut(prog(t - B[3], C.b04_spec_t, 0.30));
    const c2 = expoOut(prog(t - B[3], C.b04_spec_t + 0.14, 0.30));
    el('s4-chip1').style.opacity = c1.toFixed(3);
    el('s4-chip1').style.transform = `translate3d(0, ${{(lerp(24, 0, c1)).toFixed(2)}}px, 0)`;
    el('s4-chip2').style.opacity = c2.toFixed(3);
    el('s4-chip2').style.transform = `translate3d(0, ${{(lerp(24, 0, c2)).toFixed(2)}}px, 0)`;

    // Whip-pan IN from B03
    const w34 = quartInOut(prog(t, T34[0], T34[1]));
    s4.style.transform = `translate3d(${{(lerp(1080, 0, w34)).toFixed(2)}}px, 0, 0)`;
    if (w34 > 0 && w34 < 1) {{
      s4.style.filter = 'url(#blur-x)';
    }} else {{
      s4.style.filter = 'none';
    }}
  }}

  // ---------------- B05: LIGHT BRUTALIST MONOLITH ----------------
  if (s5.style.visibility === 'visible') {{
    const lt = Math.max(0, t - B[4] + 0.08);
    const drift = prog(t, B[4], D[4]);
    el('s5-cam').style.transform = `scale(${{lerp(1.0, 1.03, drift).toFixed(5)}})`;

    // Curtain drop IN from top
    const c45 = expoOut(prog(t, T45[0], T45[1]));
    s5.style.clipPath = `inset(0 0 ${{((1 - c45) * 100).toFixed(2)}}% 0)`;

    // Monolith rises smoothly from bottom
    const monoY = lerp(340, 0, expoOut(prog(lt, 0.02, 0.56)));
    el('s5-mono').style.transform = `translate3d(0, ${{monoY.toFixed(2)}}px, 0)`;

    el('s5-t1').style.transform = `translate3d(0, ${{lerp(115, 0, expoOut(prog(lt, 0.12, 0.32))).toFixed(2)}}%, 0)`;
    el('s5-t2').style.transform = `translate3d(0, ${{lerp(115, 0, expoOut(prog(lt, 0.19, 0.36))).toFixed(2)}}%, 0)`;

    const p1 = expoOut(prog(t - B[4], C.b05_p1_t, 0.28));
    const p2 = expoOut(prog(t - B[4], C.b05_p2_t, 0.28));
    el('s5-p1').style.clipPath = `inset(0 ${{((1 - p1) * 100).toFixed(2)}}% 0 0)`;
    el('s5-p2').style.clipPath = `inset(0 ${{((1 - p2) * 100).toFixed(2)}}% 0 0)`;

    // Whip-pan OUT L -> R into B06
    const w56 = quartInOut(prog(t, T56[0], T56[1]));
    s5.style.transform = `translate3d(${{(lerp(0, 1080, w56)).toFixed(2)}}px, 0, 0)`;
    if (w56 > 0 && w56 < 1) {{
      const bh = blurBell(t, T56[0], T56[1]) * 24;
      bxNode.setAttribute('stdDeviation', `${{bh.toFixed(2)}} 0`);
      s5.style.filter = 'url(#blur-x)';
    }} else {{
      s5.style.filter = 'none';
    }}
  }}

  // ---------------- B06: DARK LEFT-PROFILE CLIMAX + DUAL PARALLAX ----------------
  if (s6.style.visibility === 'visible') {{
    const lt = Math.max(0, t - B[5] + 0.14);
    const localB6 = t - B[5];
    const camS = lerp(1.06, 1.0, expoOut(prog(lt, 0, 0.50))) + prog(localB6, 0, D[5]) * 0.025;
    el('s6-cam').style.transform = `scale(${{camS.toFixed(5)}})`;

    el('s6-para1').style.transform = `translate3d(${{(-20 - lt * 132).toFixed(2)}}px, 0, 0)`;
    el('s6-para2').style.transform = `translate3d(${{(-1380 + lt * 128).toFixed(2)}}px, 0, 0)`;

    const ux = lerp(-64, 58, cubicOut(prog(lt, 0, D[5] + 0.2)));
    el('s6-unit').style.transform = `translate3d(${{ux.toFixed(2)}}px, 0, 0)`;

    // Two-phase masked swap (ZERO ghosting!)
    const sw = quartInOut(prog(localB6, C.b06_swap_t - 0.08, 0.26));
    const phAIn = expoOut(prog(lt, 0.08, 0.34));
    const phAY = lerp(108, 0, phAIn) + lerp(0, -115, sw);
    const phBY = lerp(115, 0, expoOut(prog(localB6, C.b06_swap_t, 0.32)));
    el('s6-phaseA').style.transform = `translate3d(0, ${{phAY.toFixed(2)}}%, 0)`;
    el('s6-phaseB').style.transform = `translate3d(0, ${{phBY.toFixed(2)}}%, 0)`;
    el('s6-rule').style.transform = `scaleX(${{expoOut(prog(lt, 0.18, 0.45)).toFixed(4)}})`;

    // Whip-pan IN from B05 (L -> R)
    const w56 = quartInOut(prog(t, T56[0], T56[1]));
    s6.style.transform = `translate3d(${{(lerp(-1080, 0, w56)).toFixed(2)}}px, 0, 0)`;
    if (w56 > 0 && w56 < 1) {{
      s6.style.filter = 'url(#blur-x)';
    }} else {{
      s6.style.filter = 'none';
    }}
  }}
}};

// Paint Frame 0 immediately
window.seek(0);
</script>
</body>
</html>
"""


def build_audio_mix(
    timings: dict[str, Any],
    beat_ids: list[str],
    beat_starts: list[float],
    total_dur: float,
    cues: dict[str, float],
    out_wav: Path,
) -> None:
    inputs: list[str] = []
    fc: list[str] = []

    for i, bid in enumerate(beat_ids):
        wav = Path(timings[bid]["wav"])
        inputs.extend(["-i", str(wav)])
        delay_ms = int(round(beat_starts[i] * 1000))
        fc.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={delay_ms}|{delay_ms}[vo{i}]")

    bgm_idx = len(beat_ids)
    inputs.extend(["-stream_loop", "-1", "-i", str(BGM_PATH)])
    fade_st = max(0.5, total_dur - 0.50)
    fc.append(
        f"[{bgm_idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
        f"atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS,"
        f"volume=0.088,afade=t=in:st=0:d=0.22,afade=t=out:st={fade_st:.3f}:d=0.50[bgm]"
    )

    sfx_events: list[tuple[Path, float, float]] = [
        (SFX_IMPACT, 0.00, 0.20),                              # B01 hook
        (SFX_WHOOSH, max(0.0, beat_starts[1] - 0.12), 0.22),   # B01->B02 whip-slide
        (SFX_IMPACT, beat_starts[2], 0.26),                    # B02->B03 polarity slam
        (SFX_POP, beat_starts[2] + cues["b03_badge_t"], 0.17), # B03 RESPONSE LOCKED
        (SFX_WHOOSH, max(0.0, beat_starts[3] - 0.12), 0.24),   # B03->B04 horizontal whip-pan
        (SFX_POP, beat_starts[3] + cues["b04_spec_t"], 0.16),  # B04 spec chips
        (SFX_WHOOSH, max(0.0, beat_starts[4] - 0.06), 0.19),   # B04->B05 curtain drop
        (SFX_POP, beat_starts[4] + cues["b05_p1_t"], 0.15),    # B05 red pill
        (SFX_POP, beat_starts[4] + cues["b05_p2_t"], 0.15),    # B05 black pill
        (SFX_WHOOSH, max(0.0, beat_starts[5] - 0.12), 0.24),   # B05->B06 whip-pan
        (SFX_IMPACT, beat_starts[5], 0.27),                    # B06 climax drop
        (SFX_POP, beat_starts[5] + cues["b06_swap_t"], 0.17),  # B06 CTA mask swap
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


def generate_qa_artifacts(mp4_path: Path, beat_starts: list[float], beat_durs: list[float]) -> None:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="_v2_qa_", dir=str(PILOT_DIR)))
    try:
        # 1) 6-beat mid-point sheet (3x2)
        mids: list[Path] = []
        for idx, (st, dr) in enumerate(zip(beat_starts, beat_durs)):
            ts = st + min(dr * 0.65, max(0.20, dr - 0.30))
            fp = tmp / f"mid_{idx}.jpg"
            run_ffmpeg(["-ss", f"{ts:.3f}", "-i", str(mp4_path), "-frames:v", "1", "-vf", "scale=420:747", "-q:v", "2", str(fp)])
            mids.append(fp)
        out_6 = QA_DIR / "pilot_v2_6beats_qa.jpg"
        run_ffmpeg([
            *[x for p in mids for x in ("-i", str(p))],
            "-filter_complex",
            "[0:v][1:v][2:v]hstack=inputs=3[r1];[3:v][4:v][5:v]hstack=inputs=3[r2];[r1][r2]vstack=inputs=2[out]",
            "-map", "[out]", "-q:v", "2", str(out_6),
        ])
        print(f"Saved 6-beat QA sheet: {out_6.relative_to(ROOT_DIR)}")

        # 2) 4-frame transition strip across B03 -> B04 horizontal whip-pan!
        t_cut = beat_starts[3]
        t_frames = [t_cut - 0.10, t_cut - 0.02, t_cut + 0.05, t_cut + 0.22]
        strips: list[Path] = []
        for idx, ts in enumerate(t_frames):
            fp = tmp / f"tr_{idx}.jpg"
            run_ffmpeg(["-ss", f"{max(0.0, ts):.3f}", "-i", str(mp4_path), "-frames:v", "1", "-vf", "scale=420:747", "-q:v", "2", str(fp)])
            strips.append(fp)
        out_tr = QA_DIR / "pilot_v2_transition_strip.jpg"
        run_ffmpeg([
            *[x for p in strips for x in ("-i", str(p))],
            "-filter_complex", "[0:v][1:v][2:v][3:v]hstack=inputs=4[out]",
            "-map", "[out]", "-q:v", "2", str(out_tr),
        ])
        print(f"Saved transition strip: {out_tr.relative_to(ROOT_DIR)}")

        # 3) 1:1 native-width Thai text-box QA sheet (B01..B06 text bands)
        crop_specs = [
            (beat_starts[0] + 0.45, "crop=1080:300:0:320"),
            (beat_starts[1] + beat_durs[1] * 0.65, "crop=1080:320:0:310"),
            (beat_starts[2] + beat_durs[2] * 0.78, "crop=1080:430:0:365"),
            (beat_starts[3] + beat_durs[3] * 0.78, "crop=1080:360:0:315"),
            (beat_starts[4] + beat_durs[4] * 0.80, "crop=1080:420:0:310"),
            (beat_starts[5] + max(0.30, beat_durs[5] - 0.35), "crop=1080:360:0:355"),
        ]
        crops: list[Path] = []
        for idx, (ts, cr) in enumerate(crop_specs):
            fp = tmp / f"crop_{idx}.png"
            run_ffmpeg(["-ss", f"{ts:.3f}", "-i", str(mp4_path), "-frames:v", "1", "-vf", cr, str(fp)])
            crops.append(fp)
        out_tb = QA_DIR / "pilot_v2_textbox_qa.png"
        run_ffmpeg([
            *[x for p in crops for x in ("-i", str(p))],
            "-filter_complex", "[0:v][1:v][2:v][3:v][4:v][5:v]vstack=inputs=6[out]",
            "-map", "[out]", str(out_tb),
        ])
        print(f"Saved 1:1 Thai text-box QA sheet: {out_tb.relative_to(ROOT_DIR)}")

        # 4) Exact Frame-0 proof
        out_f0 = QA_DIR / "pilot_v2_frame0.png"
        run_ffmpeg(["-ss", "0.000", "-i", str(mp4_path), "-frames:v", "1", str(out_f0)])
        print(f"Saved Frame-0 proof: {out_f0.relative_to(ROOT_DIR)}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main() -> int:
    configure_stdio()
    parser = argparse.ArgumentParser()
    parser.add_argument("--bench-20", action="store_true", help="Write HTML and benchmark first 20 frames only.")
    parser.add_argument("--workers", type=int, default=WORKERS, help="Parallel Edge CDP worker count.")
    args = parser.parse_args()

    if not TIMINGS_PATH.exists():
        raise FileNotFoundError(f"Missing {TIMINGS_PATH}")

    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    beat_ids = ["B01", "B02", "B03", "B04", "B05", "B06"]
    beat_durs = [round(float(timings[b]["duration"]) + BEAT_PAD, 3) for b in beat_ids]
    beat_starts: list[float] = []
    acc = 0.0
    for d in beat_durs:
        beat_starts.append(round(acc, 3))
        acc += d
    total_dur = round(acc, 3)

    cues = {
        "b03_badge_t": round(pick_pause_time(timings["B03"].get("pauses", []), 0.56, beat_durs[2], 1.20, beat_durs[2] - 0.55), 3),
        "b04_spec_t": round(pick_pause_time(timings["B04"].get("pauses", []), 0.42, beat_durs[3], 0.90, beat_durs[3] - 0.80), 3),
        "b05_p1_t": 0.45,
        "b05_p2_t": round(pick_pause_time(timings["B05"].get("pauses", []), 0.52, beat_durs[4], 1.25, beat_durs[4] - 0.55), 3),
        "b06_swap_t": round(pick_pause_time(timings["B06"].get("pauses", []), 0.60, beat_durs[5], 2.00, beat_durs[5] - 0.95), 3),
    }

    print("V2 Beat Schedule:")
    for bid, st, dr in zip(beat_ids, beat_starts, beat_durs):
        print(f"  {bid}: {st:5.2f}s -> {st+dr:5.2f}s ({dr:.2f}s | VO {timings[bid]['duration']:.2f}s)")
    total_frames = int(math.ceil(total_dur * FPS))
    print(f"TOTAL V2 RUNTIME: {total_dur:.2f}s ({total_frames} frames) | cues={cues}")

    PILOT_DIR.mkdir(parents=True, exist_ok=True)
    cfg = {"starts": beat_starts, "durs": beat_durs, "total_dur": total_dur, "cues": cues}
    HTML_OUT.write_text(build_html(cfg), encoding="utf-8")
    print(f"Wrote HTML composition: {HTML_OUT.relative_to(ROOT_DIR)}")

    work = Path(tempfile.mkdtemp(prefix="_v2_work_", dir=str(PILOT_DIR)))
    try:
        if args.bench_20:
            bench_mp4 = work / "bench20.mp4"
            t0 = time.time()
            proc = subprocess.run([
                "node", str(CDP_SCRIPT),
                str(HTML_OUT), str(bench_mp4),
                "--fps", str(FPS),
                "--subframes", str(SUBFRAMES),
                "--start-frame", "0",
                "--end-frame", "20",
                "--label", "BENCH",
                "--ffmpeg", FFMPEG,
            ])
            dt = time.time() - t0
            if proc.returncode != 0:
                raise RuntimeError(f"Benchmark failed (exit {proc.returncode})")
            print(f"BENCHMARK 20 frames total (incl. browser startup): {dt:.2f}s ({20/max(0.01, dt):.2f} fps effective)")
            return 0

        n_workers = max(1, min(args.workers, total_frames))
        chunk = math.ceil(total_frames / n_workers)
        procs: list[tuple[str, Path, subprocess.Popen]] = []
        shard_paths: list[Path] = []
        t0 = time.time()
        print(f"Launching {n_workers} parallel Edge CDP workers ({FPS} fps, subframes={SUBFRAMES})...")
        for w_idx in range(n_workers):
            sf = w_idx * chunk
            ef = min(total_frames, sf + chunk)
            if sf >= ef:
                break
            sp = work / f"shard_{w_idx:02d}.mp4"
            shard_paths.append(sp)
            lbl = f"W{w_idx+1}"
            p = subprocess.Popen([
                "node", str(CDP_SCRIPT),
                str(HTML_OUT), str(sp),
                "--fps", str(FPS),
                "--subframes", str(SUBFRAMES),
                "--start-frame", str(sf),
                "--end-frame", str(ef),
                "--label", lbl,
                "--ffmpeg", FFMPEG,
            ])
            procs.append((lbl, sp, p))

        failed = []
        for lbl, sp, p in procs:
            rc = p.wait()
            if rc != 0 or not sp.exists():
                failed.append(f"{lbl} (exit {rc})")
        if failed:
            raise RuntimeError(f"Shard worker failure: {', '.join(failed)}")
        print(f"All {len(procs)} workers finished in {time.time()-t0:.1f}s ({total_frames/(time.time()-t0):.1f} aggregate fps)!")

        # Lossless FFmpeg concat (identical H.264 params & fixed GOP=30)
        concat_txt = work / "shards.txt"
        concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in shard_paths), encoding="utf-8")
        video_only = work / "video_v2.mp4"
        run_ffmpeg([
            "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-c:v", "copy", "-movflags", "+faststart", str(video_only),
        ])

        print("Mixing audio track (VO + BGM + transition SFX)...")
        mixed_wav = work / "mixed_v2.wav"
        build_audio_mix(timings, beat_ids, beat_starts, total_dur, cues, mixed_wav)

        run_ffmpeg([
            "-i", str(video_only),
            "-i", str(mixed_wav),
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-shortest", "-movflags", "+faststart",
            str(MP4_OUT),
        ])
        print(f"\nDONE V2: {MP4_OUT.relative_to(ROOT_DIR)} ({MP4_OUT.stat().st_size:,} bytes | {total_dur:.2f}s)")

        (PILOT_DIR / "pilot-unicorn-v2-timings.json").write_text(
            json.dumps({"total_duration": total_dur, "starts": beat_starts, "durs": beat_durs, "cues": cues}, indent=2),
            encoding="utf-8",
        )
        generate_qa_artifacts(MP4_OUT, beat_starts, beat_durs)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
