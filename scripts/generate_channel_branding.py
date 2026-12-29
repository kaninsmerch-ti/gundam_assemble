#!/usr/bin/env python3
"""
Generate @tk.tabletop V4 Minimalist Dark-Matte YouTube Channel Banner (2560x1440)
and V3 Generic Tabletop Avatar (1000x1000) using Headless Google Chrome + HarfBuzz
(@font-face Kanit & Prompt).
"""
import base64
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw

REPO_ROOT = Path("/home/antigravity/kaninsmerch-ti/gundam_assemble")
BRANDING_DIR = REPO_ROOT / "assets" / "channel-branding"
FONTS_DIR = REPO_ROOT / "assets" / "fonts"
ARTIFACT_DIR = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/"
    "48acb83d-0127-4def-9fad-e7666c3635c2"
)
SCRATCH_DIR = ARTIFACT_DIR / "scratch"
SCRATCH_DIR.mkdir(parents=True, exist_ok=True)

AVATAR_SRC = ARTIFACT_DIR / "tk_tabletop_avatar_v3_1798549658715.jpg"
AVATAR_OUT = BRANDING_DIR / "tk-tabletop-avatar.png"
BANNER_OUT = BRANDING_DIR / "tk-tabletop-banner.png"


def file_to_data_uri(path: Path, mime: str) -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{data}"


def export_avatar():
    img = Image.open(AVATAR_SRC).convert("RGBA")
    img = img.resize((1000, 1000), Image.Resampling.LANCZOS)
    img.save(AVATAR_OUT, format="PNG", optimize=True)
    print(f"Saved avatar: {AVATAR_OUT} ({img.size})")

    # Circular crop QA preview (440px, 160px, 72px on Dark & Light backgrounds)
    qa = Image.new("RGBA", (1160, 560), (14, 18, 26, 255))
    circle_size = 440
    resized = img.resize((circle_size, circle_size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (circle_size, circle_size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, circle_size - 1, circle_size - 1), fill=255)
    qa.paste(resized, (60, 60), mask)

    for sz, bg, x_pos, y_pos in [
        (160, (15, 15, 15, 255), 580, 70),
        (160, (255, 255, 255, 255), 800, 70),
        (72, (15, 15, 15, 255), 624, 310),
        (72, (255, 255, 255, 255), 844, 310),
    ]:
        pad = 24
        card = Image.new("RGBA", (sz + pad * 2, sz + pad * 2), bg)
        sm = img.resize((sz, sz), Image.Resampling.LANCZOS)
        sm_mask = Image.new("L", (sz, sz), 0)
        ImageDraw.Draw(sm_mask).ellipse((0, 0, sz - 1, sz - 1), fill=255)
        card.paste(sm, (pad, pad), sm_mask)
        qa.paste(card, (x_pos, y_pos))

    qa_path = SCRATCH_DIR / "qa_avatar_circle_preview_v3.png"
    qa.save(qa_path)
    print(f"Saved avatar QA preview: {qa_path}")


def build_banner_html() -> str:
    kanit_eb = file_to_data_uri(FONTS_DIR / "Kanit-ExtraBold.ttf", "font/ttf")
    kanit_b = file_to_data_uri(FONTS_DIR / "Kanit-Bold.ttf", "font/ttf")
    prompt_sb = file_to_data_uri(FONTS_DIR / "Prompt-SemiBold.ttf", "font/ttf")
    avatar_uri = file_to_data_uri(AVATAR_OUT, "image/png")

    # Ultra-subtle minimal architectural hex-grid SVG pattern
    hex_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="92" height="79.67" viewBox="0 0 92 79.67">'
        '<polygon points="46,1.5 90.5,27.2 90.5,78.2 46,103.9 1.5,78.2 1.5,27.2" '
        'fill="none" stroke="rgba(148,163,184,0.06)" stroke-width="1"/>'
        '<polygon points="0,27.2 46,1.5 46,-24.2 0,-49.9 -46,-24.2 -46,27.2" '
        'fill="none" stroke="rgba(148,163,184,0.06)" stroke-width="1"/>'
        '</svg>'
    )
    hex_uri = "data:image/svg+xml;base64," + base64.b64encode(hex_svg.encode("utf-8")).decode("ascii")

    return f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8" />
<style>
  @font-face {{
    font-family: 'KanitEB';
    src: url('{kanit_eb}') format('truetype');
    font-weight: 800;
  }}
  @font-face {{
    font-family: 'KanitB';
    src: url('{kanit_b}') format('truetype');
    font-weight: 700;
  }}
  @font-face {{
    font-family: 'PromptSB';
    src: url('{prompt_sb}') format('truetype');
    font-weight: 600;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}

  html, body {{
    width: 2560px;
    height: 1440px;
    overflow: hidden;
    background: #070B14;
    font-family: 'PromptSB', sans-serif;
  }}

  .canvas {{
    position: relative;
    width: 2560px;
    height: 1440px;
    overflow: hidden;
    background:
      radial-gradient(ellipse 980px 480px at 50% 50%, rgba(245, 184, 65, 0.075) 0%, rgba(245, 184, 65, 0.0) 70%),
      radial-gradient(ellipse 840px 540px at 22% 52%, rgba(225, 29, 72, 0.075) 0%, transparent 68%),
      radial-gradient(ellipse 840px 540px at 78% 48%, rgba(56, 189, 248, 0.075) 0%, transparent 68%),
      linear-gradient(180deg, #060911 0%, #0A101D 50%, #060911 100%);
  }}

  /* Whisper-subtle architectural hex grid fading softly into dark edges */
  .hex-grid {{
    position: absolute;
    inset: 0;
    background-image: url('{hex_uri}');
    background-size: 112px 97px;
    mask-image: radial-gradient(ellipse 72% 62% at 50% 50%, rgba(0,0,0,0.95) 20%, rgba(0,0,0,0.0) 100%);
  }}

  /* Minimal thin horizontal accent hairlines framing the 423px banner strip */
  .hairline-top {{
    position: absolute;
    left: 280px;
    right: 280px;
    top: 509px;
    height: 1px;
    background: linear-gradient(90deg, transparent 0%, rgba(148,163,184,0.16) 25%, rgba(245,184,65,0.34) 50%, rgba(148,163,184,0.16) 75%, transparent 100%);
  }}

  .hairline-bottom {{
    position: absolute;
    left: 280px;
    right: 280px;
    top: 930px;
    height: 1px;
    background: linear-gradient(90deg, transparent 0%, rgba(148,163,184,0.14) 25%, rgba(56,189,248,0.28) 50%, rgba(148,163,184,0.14) 75%, transparent 100%);
  }}

  /* Subtle minimalist geometric wireframe hexagon watermark behind left/right desktop margins */
  .geo-accent {{
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    width: 360px;
    height: 360px;
    opacity: 0.16;
    pointer-events: none;
  }}
  .geo-left {{ left: 110px; }}
  .geo-right {{ right: 110px; }}

  /* =========================================================
     EXACT YOUTUBE MOBILE SAFE ZONE: 1546 x 423 px
     Centered at left=507px, top=508px
     Ultra-clean editorial lockup with generous negative space
     ========================================================= */
  .safe-zone {{
    position: absolute;
    left: 507px;
    top: 508px;
    width: 1546px;
    height: 423px;
    display: flex;
    align-items: center;
    justify-content: center;
  }}

  .brand-lockup {{
    display: flex;
    align-items: center;
    gap: 48px;
  }}

  .crest-wrap {{
    position: relative;
    width: 176px;
    height: 176px;
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: center;
  }}

  .crest-ring {{
    position: absolute;
    inset: -8px;
    border-radius: 50%;
    border: 1px solid rgba(245, 184, 65, 0.28);
  }}

  .crest-img {{
    width: 176px;
    height: 176px;
    border-radius: 50%;
    object-fit: cover;
    box-shadow: 0 18px 46px rgba(0, 0, 0, 0.72);
    border: 2px solid rgba(245, 184, 65, 0.65);
  }}

  .divider {{
    width: 2px;
    height: 146px;
    background: linear-gradient(180deg, transparent 0%, rgba(245, 184, 65, 0.65) 50%, transparent 100%);
    flex-shrink: 0;
  }}

  .text-stack {{
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    justify-content: center;
    gap: 10px;
  }}

  .title-line {{
    font-family: 'KanitEB', sans-serif;
    font-size: 98px;
    line-height: 0.92;
    letter-spacing: 3px;
    text-transform: uppercase;
    display: flex;
    align-items: baseline;
    gap: 20px;
  }}

  .title-tk {{
    color: #F8FAFC;
  }}

  .title-tabletop {{
    background: linear-gradient(180deg, #FDE68A 0%, #ECCB69 58%, #CFA03B 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }}

  .subtitle-th {{
    font-family: 'PromptSB', sans-serif;
    font-size: 31px;
    line-height: 1.35;
    color: #CBD5E1;
    letter-spacing: 0.6px;
  }}

  .dot-gold {{
    color: #ECCB69;
    margin: 0 10px;
  }}

  .meta-line {{
    font-family: 'KanitB', sans-serif;
    font-size: 18px;
    letter-spacing: 5px;
    color: #64748B;
    text-transform: uppercase;
    margin-top: 2px;
  }}

  .meta-accent {{
    color: #94A3B8;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="hex-grid"></div>
    <div class="hairline-top"></div>
    <div class="hairline-bottom"></div>

    <!-- Minimal geometric hex outline accents on outer desktop wings -->
    <svg class="geo-accent geo-left" viewBox="0 0 200 200" fill="none">
      <polygon points="100,12 178,56 178,144 100,188 22,144 22,56" stroke="#E11D48" stroke-width="1.2"/>
      <polygon points="100,32 160,66 160,134 100,168 40,134 40,66" stroke="#F5B841" stroke-width="0.9" stroke-dasharray="4 6"/>
    </svg>

    <svg class="geo-accent geo-right" viewBox="0 0 200 200" fill="none">
      <polygon points="100,12 178,56 178,144 100,188 22,144 22,56" stroke="#38BDF8" stroke-width="1.2"/>
      <polygon points="100,32 160,66 160,134 100,168 40,134 40,66" stroke="#F5B841" stroke-width="0.9" stroke-dasharray="4 6"/>
    </svg>

    <!-- EXACT 1546x423 MOBILE & DESKTOP SAFE ZONE -->
    <div class="safe-zone">
      <div class="brand-lockup">
        <div class="crest-wrap">
          <div class="crest-ring"></div>
          <img class="crest-img" src="{avatar_uri}" alt="TK Tabletop Emblem" />
        </div>

        <div class="divider"></div>

        <div class="text-stack">
          <div class="title-line">
            <span class="title-tk">TK</span>
            <span class="title-tabletop">TABLETOP</span>
          </div>

          <div class="subtitle-th">
            กลยุทธ์บอร์ดเกม<span class="dot-gold">·</span>จัดทีม &amp; เด็ค<span class="dot-gold">·</span>สถิติเกมโต๊ะ
          </div>

          <div class="meta-line">
            <span class="meta-accent">STRATEGY</span>  ·  <span class="meta-accent">META</span>  ·  <span class="meta-accent">PROBABILITY</span>  ·  @TK.TABLETOP
          </div>
        </div>
      </div>
    </div>
  </div>
</body>
</html>
"""


def render_banner():
    html_path = SCRATCH_DIR / "tk_banner_v4.html"
    html_path.write_text(build_banner_html(), encoding="utf-8")

    cmd = [
        "google-chrome",
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        "--window-size=2560,1440",
        f"--screenshot={BANNER_OUT}",
        f"file://{html_path}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print("Chrome error:", res.stderr)
        sys.exit(1)

    img = Image.open(BANNER_OUT)
    print(f"Saved banner: {BANNER_OUT} ({img.size})")

    mobile_crop = img.crop((507, 508, 507 + 1546, 508 + 423))
    mobile_qa = SCRATCH_DIR / "qa_banner_mobile_safezone_v4.png"
    mobile_crop.save(mobile_qa)

    desktop_crop = img.crop((0, 508, 2560, 508 + 423))
    desktop_qa = SCRATCH_DIR / "qa_banner_desktop_crop_v4.png"
    desktop_crop.save(desktop_qa)
    print(f"Saved QA crops: {mobile_qa}, {desktop_qa}")


if __name__ == "__main__":
    export_avatar()
    render_banner()
