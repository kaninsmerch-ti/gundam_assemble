#!/usr/bin/env python3
"""
Generate @tk.tabletop YouTube Channel Banner (2560x1440) and Avatar QA previews
using Headless Google Chrome + HarfBuzz (@font-face Kanit & Prompt) and real
official Bandai miniature cutouts (AGENTS.md compliant).
"""
import base64
import os
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw

REPO_ROOT = Path("/home/antigravity/kaninsmerch-ti/gundam_assemble")
BRANDING_DIR = REPO_ROOT / "assets" / "channel-branding"
FONTS_DIR = REPO_ROOT / "assets" / "fonts"
CUTOUTS_DIR = REPO_ROOT / "assets" / "miniature-references" / "cutouts"
SCRATCH_DIR = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/"
    "48acb83d-0127-4def-9fad-e7666c3635c2/scratch"
)
SCRATCH_DIR.mkdir(parents=True, exist_ok=True)

AVATAR_SRC = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/"
    "48acb83d-0127-4def-9fad-e7666c3635c2/tk_tabletop_avatar_v2_1798548222289.jpg"
)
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

    # Create circular crop preview QA image (shows 1000px circle + 80px thumbnail sim)
    qa = Image.new("RGBA", (1160, 560), (18, 22, 30, 255))
    circle_size = 440
    resized = img.resize((circle_size, circle_size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (circle_size, circle_size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, circle_size - 1, circle_size - 1), fill=255)
    qa.paste(resized, (60, 60), mask)

    # Medium & small circular previews on dark & light backgrounds
    for idx, (sz, bg, x_pos, y_pos) in enumerate([
        (160, (15, 15, 15, 255), 580, 70),
        (160, (255, 255, 255, 255), 800, 70),
        (72, (15, 15, 15, 255), 624, 310),
        (72, (255, 255, 255, 255), 844, 310),
    ]):
        pad = 24
        card = Image.new("RGBA", (sz + pad * 2, sz + pad * 2), bg)
        sm = img.resize((sz, sz), Image.Resampling.LANCZOS)
        sm_mask = Image.new("L", (sz, sz), 0)
        ImageDraw.Draw(sm_mask).ellipse((0, 0, sz - 1, sz - 1), fill=255)
        card.paste(sm, (pad, pad), sm_mask)
        qa.paste(card, (x_pos, y_pos))

    qa_path = SCRATCH_DIR / "qa_avatar_circle_preview.png"
    qa.save(qa_path)
    print(f"Saved avatar QA preview: {qa_path}")


def build_banner_html() -> str:
    kanit_eb = file_to_data_uri(FONTS_DIR / "Kanit-ExtraBold.ttf", "font/ttf")
    kanit_b = file_to_data_uri(FONTS_DIR / "Kanit-Bold.ttf", "font/ttf")
    prompt_sb = file_to_data_uri(FONTS_DIR / "Prompt-SemiBold.ttf", "font/ttf")

    unicorn_uri = file_to_data_uri(CUTOUTS_DIR / "EX01-U01-unicorn-color.png", "image/png")
    char_uri = file_to_data_uri(CUTOUTS_DIR / "ST01-U04-chars-zaku-ii-cutout.png", "image/png")
    avatar_uri = file_to_data_uri(AVATAR_OUT, "image/png")

    # Hex grid SVG pattern
    hex_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="84" height="72.746" viewBox="0 0 84 72.746">'
        '<polygon points="42,2 82,25.09 82,70.75 42,93.84 2,70.75 2,25.09" '
        'fill="none" stroke="rgba(56,189,248,0.085)" stroke-width="1.2"/>'
        '<polygon points="0,25.09 42,2 42,-23.09 0,-46.18 -42,-23.09 -42,25.09" '
        'fill="none" stroke="rgba(56,189,248,0.085)" stroke-width="1.2"/>'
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
    background:
      radial-gradient(ellipse 900px 560px at 26% 50%, rgba(225, 29, 72, 0.24) 0%, rgba(225, 29, 72, 0.0) 70%),
      radial-gradient(ellipse 900px 560px at 75% 50%, rgba(56, 189, 248, 0.22) 0%, rgba(56, 189, 248, 0.0) 70%),
      radial-gradient(ellipse 720px 360px at 50% 50%, rgba(245, 184, 65, 0.14) 0%, rgba(245, 184, 65, 0.0) 72%),
      linear-gradient(180deg, #050811 0%, #0A1120 35%, #0D1526 50%, #0A1120 65%, #050811 100%);
    overflow: hidden;
  }}

  /* Full-bleed tactical hex grid */
  .hex-grid {{
    position: absolute;
    inset: 0;
    background-image: url('{hex_uri}');
    background-size: 96px 83px;
    opacity: 0.95;
    mask-image: radial-gradient(ellipse 88% 76% at 50% 50%, rgba(0,0,0,1) 45%, rgba(0,0,0,0.22) 100%);
  }}

  /* Subtle diagonal mecha speed beams */
  .beam-left {{
    position: absolute;
    left: -120px;
    top: 380px;
    width: 820px;
    height: 680px;
    background: linear-gradient(115deg, rgba(225,29,72,0.12) 0%, rgba(225,29,72,0.03) 40%, transparent 70%);
    transform: skewX(-24deg);
    border-right: 1px solid rgba(225, 29, 72, 0.22);
  }}

  .beam-right {{
    position: absolute;
    right: -120px;
    top: 380px;
    width: 820px;
    height: 680px;
    background: linear-gradient(-115deg, rgba(56,189,248,0.12) 0%, rgba(56,189,248,0.03) 40%, transparent 70%);
    transform: skewX(-24deg);
    border-left: 1px solid rgba(56, 189, 248, 0.22);
  }}

  /* Horizontal Desktop Ribbon Borders (y=508 to y=931 is 423px tall) */
  .ribbon-band {{
    position: absolute;
    left: 0;
    top: 508px;
    width: 2560px;
    height: 423px;
    background: linear-gradient(
      90deg,
      rgba(7, 11, 20, 0.25) 0%,
      rgba(13, 21, 38, 0.52) 20%,
      rgba(13, 21, 38, 0.68) 50%,
      rgba(13, 21, 38, 0.52) 80%,
      rgba(7, 11, 20, 0.25) 100%
    );
    border-top: 2px solid rgba(245, 184, 65, 0.26);
    border-bottom: 2px solid rgba(56, 189, 248, 0.24);
  }}

  /* Subtle TV telemetry headers/footers outside desktop band */
  .tv-top-hud {{
    position: absolute;
    top: 120px;
    left: 160px;
    right: 160px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: rgba(148, 163, 184, 0.34);
    font-family: 'KanitB', sans-serif;
    font-size: 20px;
    letter-spacing: 5px;
    text-transform: uppercase;
  }}

  .tv-bottom-hud {{
    position: absolute;
    bottom: 120px;
    left: 160px;
    right: 160px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: rgba(148, 163, 184, 0.32);
    font-family: 'KanitB', sans-serif;
    font-size: 18px;
    letter-spacing: 4px;
    text-transform: uppercase;
  }}

  .hud-line {{
    flex: 1;
    height: 1px;
    margin: 0 36px;
    background: linear-gradient(90deg, rgba(56,189,248,0.28), rgba(245,184,65,0.22), rgba(225,29,72,0.28));
  }}

  /* Outer Desktop Side HUD Widgets (visible on Desktop/TV, outside 1546px mobile safe zone) */
  .side-hud-left {{
    position: absolute;
    left: 88px;
    top: 585px;
    width: 340px;
    opacity: 0.72;
  }}

  .side-hud-right {{
    position: absolute;
    right: 88px;
    top: 585px;
    width: 340px;
    text-align: right;
    opacity: 0.72;
  }}

  .side-label {{
    font-family: 'KanitB', sans-serif;
    font-size: 16px;
    letter-spacing: 3.5px;
    color: #38BDF8;
    margin-bottom: 10px;
  }}

  .side-label.red {{
    color: #FB7185;
  }}

  .side-card {{
    background: rgba(10, 17, 32, 0.72);
    border: 1px solid rgba(56, 189, 248, 0.28);
    border-left: 4px solid #E11D48;
    border-radius: 10px;
    padding: 16px 20px;
    color: #CBD5E1;
    font-size: 18px;
    line-height: 1.55;
  }}

  .side-card.right-accent {{
    border-left: 1px solid rgba(56, 189, 248, 0.28);
    border-right: 4px solid #F5B841;
  }}

  .side-stat-big {{
    font-family: 'KanitEB', sans-serif;
    font-size: 30px;
    color: #F5B841;
    letter-spacing: 1px;
  }}

  /* =========================================================
     EXACT YOUTUBE MOBILE SAFE ZONE: 1546 x 423 px
     Centered at left=507px, top=508px
     ALL core branding, Thai copy & hero unit silhouettes sit cleanly here!
     ========================================================= */
  .safe-zone {{
    position: absolute;
    left: 507px;
    top: 508px;
    width: 1546px;
    height: 423px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 22px;
  }}

  /* Left Hero Unit: Unicorn Gundam Destroy Mode (beam saber sweeps left, hand points right toward title!) */
  .hero-left {{
    position: relative;
    width: 345px;
    height: 410px;
    display: flex;
    align-items: flex-end;
    justify-content: center;
    flex-shrink: 0;
  }}

  .hero-glow-left {{
    position: absolute;
    width: 310px;
    height: 310px;
    left: 25px;
    top: 50px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(225, 29, 72, 0.42) 0%, rgba(245, 184, 65, 0.16) 45%, transparent 72%);
    filter: blur(10px);
  }}

  .hero-left img {{
    position: relative;
    z-index: 2;
    max-width: 342px;
    max-height: 356px;
    object-fit: contain;
    margin-bottom: 18px;
    margin-left: 8px;
    filter: drop-shadow(0 10px 22px rgba(0, 0, 0, 0.85)) drop-shadow(0 0 14px rgba(225, 29, 72, 0.35));
  }}

  /* Right Hero Unit: Char's Zaku II (Bazooka aims into frame, crisp Crimson/Gold accent!) */
  .hero-right {{
    position: relative;
    width: 300px;
    height: 410px;
    display: flex;
    align-items: flex-end;
    justify-content: center;
    flex-shrink: 0;
  }}

  .hero-glow-right {{
    position: absolute;
    width: 290px;
    height: 290px;
    right: 5px;
    top: 55px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(56, 189, 248, 0.38) 0%, rgba(245, 184, 65, 0.18) 48%, transparent 74%);
    filter: blur(10px);
  }}

  .hero-right img {{
    position: relative;
    z-index: 2;
    max-width: 280px;
    max-height: 354px;
    object-fit: contain;
    margin-bottom: 18px;
    filter: drop-shadow(0 10px 22px rgba(0, 0, 0, 0.85)) drop-shadow(0 0 14px rgba(56, 189, 248, 0.32));
  }}

  /* Center Command Stack */
  .center-stack {{
    position: relative;
    z-index: 5;
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 0 14px;
  }}

  .eyebrow-row {{
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 4px;
  }}

  .eyebrow-line {{
    width: 34px;
    height: 2px;
    background: linear-gradient(90deg, transparent, #38BDF8);
  }}

  .eyebrow-line.right {{
    background: linear-gradient(90deg, #38BDF8, transparent);
  }}

  .eyebrow {{
    font-family: 'KanitB', sans-serif;
    font-size: 21px;
    letter-spacing: 4.5px;
    color: #38BDF8;
    text-transform: uppercase;
    text-shadow: 0 0 14px rgba(56, 189, 248, 0.45);
  }}

  .brand-row {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 18px;
    margin-bottom: 6px;
  }}

  .mini-crest {{
    width: 78px;
    height: 78px;
    border-radius: 50%;
    border: 2.5px solid #F5B841;
    box-shadow: 0 0 18px rgba(245, 184, 65, 0.45);
    object-fit: cover;
    flex-shrink: 0;
  }}

  .brand-title {{
    font-family: 'KanitEB', sans-serif;
    font-size: 86px;
    line-height: 0.96;
    letter-spacing: 2px;
    text-transform: uppercase;
    display: flex;
    align-items: baseline;
    gap: 16px;
    filter: drop-shadow(0 6px 14px rgba(0, 0, 0, 0.78));
  }}

  .brand-tk {{
    color: #FFFFFF;
  }}

  .brand-tabletop {{
    background: linear-gradient(180deg, #FFF3B0 0%, #F5B841 55%, #D98A16 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }}

  .thai-tagline {{
    font-family: 'PromptSB', sans-serif;
    font-size: 31px;
    line-height: 1.35;
    color: #F8FAFC;
    letter-spacing: 0.4px;
    margin-top: 2px;
    margin-bottom: 18px;
    text-shadow: 0 3px 10px rgba(0, 0, 0, 0.85);
  }}

  .thai-dot {{
    color: #F5B841;
    margin: 0 8px;
  }}

  .pills-row {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 14px;
    margin-bottom: 15px;
  }}

  .pill {{
    font-family: 'KanitB', sans-serif;
    font-size: 20px;
    letter-spacing: 1.5px;
    padding: 8px 20px;
    border-radius: 999px;
    text-transform: uppercase;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.45);
  }}

  .pill-gold {{
    background: linear-gradient(135deg, rgba(245, 184, 65, 0.24), rgba(217, 138, 22, 0.14));
    border: 2px solid #F5B841;
    color: #FFE494;
  }}

  .pill-red {{
    background: linear-gradient(135deg, rgba(225, 29, 72, 0.26), rgba(159, 18, 57, 0.14));
    border: 2px solid #FB7185;
    color: #FFE4E6;
  }}

  .pill-cyan {{
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.24), rgba(14, 116, 144, 0.14));
    border: 2px solid #38BDF8;
    color: #E0F2FE;
  }}

  .pill-hex {{
    width: 10px;
    height: 10px;
    background: currentColor;
    clip-path: polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);
    display: inline-block;
  }}

  .schedule-bar {{
    font-family: 'PromptSB', sans-serif;
    font-size: 20px;
    color: #CBD5E1;
    letter-spacing: 0.6px;
    display: flex;
    align-items: center;
    gap: 14px;
  }}

  .handle-highlight {{
    font-family: 'KanitB', sans-serif;
    color: #F5B841;
    letter-spacing: 1px;
  }}

  /* Corner tech brackets inside safe zone */
  .bracket {{
    position: absolute;
    width: 24px;
    height: 24px;
    border-color: rgba(245, 184, 65, 0.55);
    border-style: solid;
    pointer-events: none;
  }}
  .b-tl {{ top: 14px; left: 14px; border-width: 3px 0 0 3px; }}
  .b-tr {{ top: 14px; right: 14px; border-width: 3px 3px 0 0; }}
  .b-bl {{ bottom: 14px; left: 14px; border-width: 0 0 3px 3px; }}
  .b-br {{ bottom: 14px; right: 14px; border-width: 0 3px 3px 0; }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="hex-grid"></div>
    <div class="beam-left"></div>
    <div class="beam-right"></div>
    <div class="ribbon-band"></div>

    <!-- TV Full-Bleed Telemetry Top/Bottom -->
    <div class="tv-top-hud">
      <span>TK.TABLETOP // SYSTEM ONLINE</span>
      <div class="hud-line"></div>
      <span>TABLETOP WARGAMES &amp; STRATEGY LAB</span>
    </div>

    <div class="tv-bottom-hud">
      <span>STRATEGY • PROBABILITY • COMPETITIVE PLAY</span>
      <div class="hud-line"></div>
      <span>MINIATURES • BOARD GAMES • DECKBUILDING</span>
    </div>

    <!-- Desktop Outer Flank HUD Cards (visible on Desktop & TV) -->
    <div class="side-hud-left">
      <div class="side-label red">COMPETITIVE ANALYSIS</div>
      <div class="side-card">
        <div class="side-stat-big">META &amp; TACTICS</div>
        Team Comp &amp; Deckbuilding<br/>Map &amp; Matchup Breakdowns
      </div>
    </div>

    <div class="side-hud-right">
      <div class="side-label">DATA &amp; SIMULATION</div>
      <div class="side-card right-accent">
        <div class="side-stat-big">DICE &amp; ODDS</div>
        Probability &amp; Simulation<br/>Real Numbers, Zero Guesswork
      </div>
    </div>

    <!-- EXACT 1546x423 MOBILE & DESKTOP SAFE ZONE -->
    <div class="safe-zone">
      <div class="bracket b-tl"></div>
      <div class="bracket b-tr"></div>
      <div class="bracket b-bl"></div>
      <div class="bracket b-br"></div>

      <!-- Left Featured Miniature Cutout (swappable anytime in script) -->
      <div class="hero-left">
        <div class="hero-glow-left"></div>
        <img src="{unicorn_uri}" alt="Featured Miniature Left" />
      </div>

      <!-- Center Typography Block -->
      <div class="center-stack">
        <div class="eyebrow-row">
          <div class="eyebrow-line"></div>
          <div class="eyebrow">TABLETOP STRATEGY &amp; COMPETITIVE LAB</div>
          <div class="eyebrow-line right"></div>
        </div>

        <div class="brand-row">
          <img class="mini-crest" src="{avatar_uri}" alt="TK Crest" />
          <div class="brand-title">
            <span class="brand-tk">TK</span>
            <span class="brand-tabletop">TABLETOP</span>
          </div>
        </div>

        <div class="thai-tagline">
          กลยุทธ์บอร์ดเกม<span class="thai-dot">•</span>จัดทีม &amp; เด็ค<span class="thai-dot">•</span>แผนการเล่น<span class="thai-dot">•</span>สถิติเกมโต๊ะ
        </div>

        <div class="pills-row">
          <div class="pill pill-gold"><span class="pill-hex"></span>STRATEGY &amp; META</div>
          <div class="pill pill-red"><span class="pill-hex"></span>TEAM &amp; DECK LAB</div>
          <div class="pill pill-cyan"><span class="pill-hex"></span>MATH &amp; PROBABILITY</div>
        </div>

        <div class="schedule-bar">
          <span class="handle-highlight">@tk.tabletop</span>
          <span>|</span>
          <span>เจาะลึกเมต้า · กลยุทธ์ · สถิติบอร์ดเกมทุกสัปดาห์</span>
        </div>
      </div>

      <!-- Right Featured Miniature Cutout (swappable anytime in script) -->
      <div class="hero-right">
        <div class="hero-glow-right"></div>
        <img src="{char_uri}" alt="Featured Miniature Right" />
      </div>
    </div>
  </div>
</body>
</html>
"""


def render_banner():
    html_path = SCRATCH_DIR / "tk_banner_v2.html"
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

    # Generate exact Mobile Safe Zone crop (1546x423) and Desktop crop (2560x423) for 1:1 QA!
    mobile_crop = img.crop((507, 508, 507 + 1546, 508 + 423))
    mobile_qa = SCRATCH_DIR / "qa_banner_mobile_safezone.png"
    mobile_crop.save(mobile_qa)

    desktop_crop = img.crop((0, 508, 2560, 508 + 423))
    desktop_qa = SCRATCH_DIR / "qa_banner_desktop_crop.png"
    desktop_crop.save(desktop_qa)
    print(f"Saved QA crops: {mobile_qa}, {desktop_qa}")


if __name__ == "__main__":
    export_avatar()
    render_banner()
