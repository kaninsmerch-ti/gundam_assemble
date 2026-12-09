"""
Gundam Assemble — Stat Card & CapCut Overlay Generator
======================================================
Reads unit stats directly from database/master_database.json and renders
crisp, transparent RGBA PNG overlays (Stat Cards, Verdict Stamps, Hook/Proof
Banners, and 9:16 Safe-Zone Previews) using local headless Microsoft Edge.

Examples:
    # Generate the full Reel #1 starter pack (Vidar + Char's Zaku II + Verdicts + 9:16 Previews)
    python scripts/generate_overlays.py --preset reel01

    # Generate a transparent Stat Card for ANY of the 51 units in master_database.json
    python scripts/generate_overlays.py --unit ST01-U06 --theme blue --tier S-TIER
    python scripts/generate_overlays.py --unit EX02-U01 --theme blue --tier S-TIER --note "Energy & Reposition Slingshot"

    # Generate a custom Verdict Stamp or Hook Banner
    python scripts/generate_overlays.py --verdict-style stamp --badge "S-TIER" --title "ตัวเมต้ากล่องเริ่มต้น" --theme gold --out assets/overlays/custom-stamp.png
    python scripts/generate_overlays.py --verdict-style banner --eyebrow "GUNDAM ASSEMBLE · ST01" --title "2 ตัว [[S-TIER]] ในกล่องแรก?!" --subtitle "กันพลา 5 ซม. สวยไม่พอ ดันโกงติดเมต้า" --theme blue --out assets/overlays/custom-banner.png
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "database" / "master_database.json"
BG_DIR = ROOT_DIR / "assets" / "backgrounds"
OUT_DIR = ROOT_DIR / "assets" / "overlays"
PREVIEW_DIR = OUT_DIR / "previews"

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]

THEMES: dict[str, dict[str, str]] = {
    "blue": {
        "accent": "#38d9f5",
        "accent_soft": "rgba(56, 217, 245, 0.22)",
        "accent_glow": "rgba(56, 217, 245, 0.45)",
        "accent2": "#ffd166",
        "bg_top": "rgba(10, 20, 36, 0.92)",
        "bg_bot": "rgba(6, 12, 22, 0.95)",
        "panel": "rgba(16, 32, 54, 0.72)",
        "border_dim": "rgba(56, 217, 245, 0.34)",
        "badge_bg": "linear-gradient(135deg, #00c6ff 0%, #0072ff 100%)",
        "badge_fg": "#ffffff",
        "highlight": "#ffe066",
    },
    "crimson": {
        "accent": "#ff473d",
        "accent_soft": "rgba(255, 71, 61, 0.24)",
        "accent_glow": "rgba(255, 71, 61, 0.48)",
        "accent2": "#ffcc33",
        "bg_top": "rgba(32, 10, 14, 0.93)",
        "bg_bot": "rgba(16, 6, 8, 0.96)",
        "panel": "rgba(52, 16, 22, 0.72)",
        "border_dim": "rgba(255, 71, 61, 0.38)",
        "badge_bg": "linear-gradient(135deg, #ff4b2b 0%, #c8102e 100%)",
        "badge_fg": "#ffffff",
        "highlight": "#ffd166",
    },
    "gold": {
        "accent": "#f7b731",
        "accent_soft": "rgba(247, 183, 49, 0.24)",
        "accent_glow": "rgba(247, 183, 49, 0.50)",
        "accent2": "#ff5252",
        "bg_top": "rgba(28, 22, 10, 0.93)",
        "bg_bot": "rgba(14, 11, 6, 0.96)",
        "panel": "rgba(48, 36, 16, 0.72)",
        "border_dim": "rgba(247, 183, 49, 0.42)",
        "badge_bg": "linear-gradient(135deg, #ffe259 0%, #f7971e 100%)",
        "badge_fg": "#120d04",
        "highlight": "#ffe066",
    },
    "emerald": {
        "accent": "#2ee6a6",
        "accent_soft": "rgba(46, 230, 166, 0.22)",
        "accent_glow": "rgba(46, 230, 166, 0.45)",
        "accent2": "#ffd166",
        "bg_top": "rgba(8, 28, 24, 0.93)",
        "bg_bot": "rgba(5, 16, 14, 0.96)",
        "panel": "rgba(14, 46, 38, 0.72)",
        "border_dim": "rgba(46, 230, 166, 0.36)",
        "badge_bg": "linear-gradient(135deg, #00f5a0 0%, #00b894 100%)",
        "badge_fg": "#051914",
        "highlight": "#ffe066",
    },
}

FONT_STACK = "'Bahnschrift', 'Leelawadee UI', 'Segoe UI', 'Tahoma', sans-serif"


def find_browser() -> Path:
    for candidate in EDGE_CANDIDATES:
        if candidate.exists():
            return candidate
    raise FileNotFoundError(
        "Could not find Microsoft Edge or Google Chrome to render PNG overlays."
    )


def load_database() -> dict[str, Any]:
    return json.loads(DB_PATH.read_text(encoding="utf-8"))


def find_unit(db: dict[str, Any], query: str) -> dict[str, Any]:
    q = query.strip().lower()
    for unit in db["units"]:
        if unit["id"].lower() == q:
            return unit
    for unit in db["units"]:
        if q in unit["name"].lower() or q in unit.get("model_number", "").lower():
            return unit
    raise ValueError(f"Unit not found in master_database.json: {query!r}")


def format_markup(text: str, accent_class: str = "hl") -> str:
    """Escape HTML and convert [[highlight]] markers into styled <span> tags."""
    escaped = html.escape(text)
    return re.sub(
        r"\[\[(.+?)\]\]",
        rf'<span class="{accent_class}">\1</span>',
        escaped,
    )


def highlight_game_terms(text: str) -> str:
    """Highlight key Gundam Assemble rules keywords in weapon/ability descriptions."""
    escaped = html.escape(text)
    patterns = [
        (r"\b(Timeline 0|TL 0)\b", r'<span class="kw-gold">\1</span>'),
        (r"\b(Fracture|Disarm|Slow|Destroy 1 Upgrade|Deactivate all Shield Upgrades)\b", r'<span class="kw-red">\1</span>'),
        (r"(Critical:[^.]+\.?)", r'<span class="kw-gold">\1</span>'),
        (r"\b(Accuracy \+\d+|Strength \+\d+|Damage \+?\d+|Energy \d+|Dash(?:ing|es)?|Move \d+|Push \d+)\b", r'<span class="kw-cyan">\1</span>'),
    ]
    for pat, repl in patterns:
        escaped = re.sub(pat, repl, escaped)
    return escaped


def shorten_text(text: str, max_len: int = 120) -> str:
    clean = " ".join(text.split())
    if len(clean) <= max_len:
        return clean
    cut = clean[: max_len - 1]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut.rstrip(" ,;:\"") + "…"


def render_html_to_png(
    html_content: str,
    out_path: Path,
    width: int,
    height: int,
    transparent: bool = True,
) -> Path:
    browser = find_browser()
    out_path = out_path.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_overlay_"))
    try:
        html_file = tmp_dir / "render.html"
        profile_dir = tmp_dir / "profile"
        html_file.write_text(html_content, encoding="utf-8")

        cmd = [
            str(browser),
            "--headless",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={profile_dir}",
            f"--window-size={width},{height}",
            f"--screenshot={out_path}",
        ]
        if transparent:
            cmd.append("--default-background-color=00000000")
        cmd.append(html_file.as_uri())

        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode != 0 or not out_path.exists():
            raise RuntimeError(
                f"Headless render failed (exit {result.returncode}): {result.stderr}"
            )
        return out_path
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def build_stat_card_html(
    unit: dict[str, Any],
    theme_name: str = "blue",
    tier: str | None = None,
    verdict_note: str | None = None,
    ability_overrides: list[tuple[str, str, str]] | None = None,
    width: int = 940,
    height: int = 580,
) -> str:
    t = THEMES.get(theme_name, THEMES["blue"])
    traits_str = " · ".join(unit.get("traits", [])[:2]).upper()
    model_no = html.escape(unit.get("model_number") or unit["id"])
    unit_id = html.escape(unit["id"])
    unit_name = html.escape(unit["name"].upper())
    subtitle = html.escape(unit.get("subtitle", ""))

    tier_html = ""
    if tier:
        tier_html = f'<div class="tier-pill">{html.escape(tier)}</div>'

    attacks_html_parts = []
    for atk in unit.get("attacks", [])[:2]:
        atk_name = html.escape(atk["name"])
        tl_cost = html.escape(str(atk.get("tl_cost", "-")))
        rng = html.escape(str(atk.get("range", "-")))
        strength = html.escape(str(atk.get("strength", "-")))
        eff = highlight_game_terms(shorten_text(atk.get("effects", ""), 110))
        attacks_html_parts.append(
            f"""
            <div class="atk-row">
              <div class="atk-left">
                <div class="atk-name">{atk_name}</div>
                <div class="atk-eff">{eff}</div>
              </div>
              <div class="atk-badges">
                <div class="mini-stat"><span class="ms-lbl">TL</span><span class="ms-val">{tl_cost}</span></div>
                <div class="mini-stat"><span class="ms-lbl">RNG</span><span class="ms-val">{rng}</span></div>
                <div class="mini-stat str-stat"><span class="ms-lbl">STR</span><span class="ms-val">{strength}</span></div>
              </div>
            </div>
            """
        )
    attacks_html = "\n".join(attacks_html_parts)

    abilities_html_parts = []
    if ability_overrides:
        for ab_type, ab_name, ab_desc in ability_overrides[:3]:
            abilities_html_parts.append(
                f"""
                <div class="ab-row">
                  <span class="ab-tag">{html.escape(ab_type)}</span>
                  <span class="ab-name">{html.escape(ab_name)}</span>
                  <span class="ab-sep">·</span>
                  <span class="ab-desc">{format_markup(ab_desc, 'kw-gold')}</span>
                </div>
                """
            )
    else:
        for ab in unit.get("abilities", [])[:3]:
            raw_type = ab.get("type", "SKILL").upper()
            short_type = {"COMMAND": "CMD", "ONGOING": "ONG", "RESPONSE": "RSP"}.get(
                raw_type, raw_type[:4]
            )
            cost = ab.get("cost", "None")
            cost_pill = ""
            if cost and cost.lower() != "none":
                cost_pill = f'<span class="ab-cost">{html.escape(cost)}</span>'
            abilities_html_parts.append(
                f"""
                <div class="ab-row">
                  <span class="ab-tag">{short_type}</span>
                  {cost_pill}
                  <span class="ab-name">{html.escape(ab['name'])}</span>
                  <span class="ab-sep">·</span>
                  <span class="ab-desc">{highlight_game_terms(shorten_text(ab.get('effect', ''), 125))}</span>
                </div>
                """
            )
    abilities_html = "\n".join(abilities_html_parts)

    footer_html = ""
    if verdict_note:
        footer_html = f"""
        <div class="card-footer">
          <span class="footer-dot"></span>
          <span class="footer-text">{format_markup(verdict_note, 'kw-gold')}</span>
        </div>
        """

    return f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    width: {width}px;
    height: {height}px;
    overflow: hidden;
    background: transparent !important;
    font-family: {FONT_STACK};
    -webkit-font-smoothing: antialiased;
  }}
  .stage {{
    width: 100%;
    height: 100%;
    padding: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .card-wrap {{
    width: 100%;
    position: relative;
    filter: drop-shadow(0 0 18px {t['accent_glow']}) drop-shadow(0 12px 24px rgba(0,0,0,0.72));
  }}
  .card-frame {{
    width: 100%;
    padding: 2.5px;
    background: linear-gradient(135deg, {t['accent']} 0%, {t['accent2']} 45%, {t['accent']} 100%);
    clip-path: polygon(22px 0, 100% 0, 100% calc(100% - 22px), calc(100% - 22px) 100%, 0 100%, 0 22px);
  }}
  .card {{
    width: 100%;
    background:
      repeating-linear-gradient(
        0deg,
        rgba(255,255,255,0.018) 0px,
        rgba(255,255,255,0.018) 1px,
        transparent 1px,
        transparent 4px
      ),
      linear-gradient(160deg, {t['bg_top']} 0%, {t['bg_bot']} 100%);
    clip-path: polygon(20px 0, 100% 0, 100% calc(100% - 20px), calc(100% - 20px) 100%, 0 100%, 0 20px);
    padding: 18px 22px 16px 22px;
    color: #f4f8ff;
    position: relative;
  }}
  .card::before {{
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
    background: linear-gradient(90deg, {t['accent']} 0%, {t['accent2']} 55%, transparent 100%);
  }}
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 14px;
    margin-bottom: 12px;
  }}
  .meta-line {{
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 3px;
  }}
  .id-pill {{
    background: {t['accent_soft']};
    border: 1px solid {t['accent']};
    color: {t['accent']};
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
    padding: 2px 8px;
    border-radius: 3px;
  }}
  .model-txt {{
    color: #9fb4cc;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1px;
  }}
  .unit-name {{
    font-size: 36px;
    font-weight: 800;
    letter-spacing: 1px;
    line-height: 1.05;
    color: #ffffff;
    text-shadow: 0 2px 10px rgba(0,0,0,0.65);
  }}
  .unit-sub {{
    font-size: 14px;
    color: #b7c9df;
    margin-top: 2px;
    letter-spacing: 0.4px;
  }}
  .header-right {{
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 6px;
    flex-shrink: 0;
  }}
  .tier-pill {{
    background: {t['badge_bg']};
    color: {t['badge_fg']};
    font-size: 20px;
    font-weight: 900;
    letter-spacing: 1.5px;
    padding: 5px 16px;
    clip-path: polygon(10px 0, 100% 0, calc(100% - 10px) 100%, 0 100%);
    box-shadow: 0 0 14px {t['accent_glow']};
  }}
  .traits-txt {{
    font-size: 12px;
    color: {t['accent']};
    letter-spacing: 1.1px;
    font-weight: 700;
    opacity: 0.9;
  }}
  .stats-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin-bottom: 12px;
  }}
  .stat-box {{
    background: {t['panel']};
    border: 1px solid {t['border_dim']};
    border-left: 4px solid {t['accent']};
    padding: 7px 14px;
    display: flex;
    align-items: baseline;
    justify-content: space-between;
  }}
  .stat-box.tl-box {{
    border-left-color: {t['accent2']};
  }}
  .stat-lbl {{
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 1.2px;
    color: #a9bed6;
  }}
  .stat-val {{
    font-size: 32px;
    font-weight: 900;
    line-height: 1;
    color: #ffffff;
  }}
  .stat-box.tl-box .stat-val {{
    color: {t['accent2']};
  }}
  .section-lbl {{
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.8px;
    color: {t['accent']};
    text-transform: uppercase;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .section-lbl::after {{
    content: "";
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, {t['border_dim']} 0%, transparent 100%);
  }}
  .attacks {{
    display: flex;
    flex-direction: column;
    gap: 8px;
    margin-bottom: 11px;
  }}
  .atk-row {{
    background: rgba(255, 255, 255, 0.045);
    border: 1px solid rgba(255, 255, 255, 0.11);
    border-radius: 4px;
    padding: 8px 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
  }}
  .atk-left {{
    flex: 1;
    min-width: 0;
  }}
  .atk-name {{
    font-size: 20px;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.15;
  }}
  .atk-eff {{
    font-size: 14px;
    color: #d6e2f0;
    line-height: 1.3;
    margin-top: 2px;
  }}
  .atk-badges {{
    display: flex;
    gap: 6px;
    flex-shrink: 0;
  }}
  .mini-stat {{
    width: 60px;
    background: rgba(0,0,0,0.42);
    border: 1px solid {t['border_dim']};
    border-radius: 4px;
    padding: 4px 4px;
    text-align: center;
  }}
  .mini-stat.str-stat {{
    background: {t['accent_soft']};
    border-color: {t['accent']};
  }}
  .ms-lbl {{
    display: block;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
    color: #9cb4ce;
  }}
  .mini-stat.str-stat .ms-lbl {{
    color: {t['accent']};
  }}
  .ms-val {{
    display: block;
    font-size: 22px;
    font-weight: 900;
    line-height: 1.05;
    color: #ffffff;
  }}
  .mini-stat.str-stat .ms-val {{
    color: {t['accent2']};
  }}
  .abilities {{
    display: flex;
    flex-direction: column;
    gap: 5px;
  }}
  .ab-row {{
    font-size: 14px;
    line-height: 1.45;
    color: #d7e4f2;
    display: block;
  }}
  .ab-tag {{
    display: inline-block;
    vertical-align: 1px;
    margin-right: 5px;
    background: {t['accent_soft']};
    color: {t['accent']};
    border: 1px solid {t['border_dim']};
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.8px;
    padding: 1px 6px;
    border-radius: 3px;
  }}
  .ab-cost {{
    display: inline-block;
    vertical-align: 1px;
    margin-right: 5px;
    background: rgba(255, 209, 102, 0.16);
    color: #ffd166;
    border: 1px solid rgba(255, 209, 102, 0.45);
    font-size: 11px;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 3px;
  }}
  .ab-name {{
    font-weight: 800;
    color: #ffffff;
  }}
  .ab-sep {{
    color: #6b8199;
    margin: 0 5px;
  }}
  .kw-gold {{ color: #ffe066; font-weight: 800; }}
  .kw-cyan {{ color: #67e8f9; font-weight: 700; }}
  .kw-red  {{ color: #ff7b72; font-weight: 800; }}
  .card-footer {{
    margin-top: 11px;
    padding-top: 9px;
    border-top: 1px dashed {t['border_dim']};
    display: flex;
    align-items: center;
    gap: 9px;
    font-size: 17px;
    font-weight: 700;
    color: #ffffff;
  }}
  .footer-dot {{
    width: 10px;
    height: 10px;
    background: {t['accent2']};
    box-shadow: 0 0 10px {t['accent2']};
    transform: rotate(45deg);
    flex-shrink: 0;
  }}
</style>
</head>
<body>
  <div class="stage">
    <div class="card-wrap">
      <div class="card-frame">
      <div class="card">
        <div class="header">
          <div>
            <div class="meta-line">
              <span class="id-pill">{unit_id}</span>
              <span class="model-txt">{model_no}</span>
            </div>
            <div class="unit-name">{unit_name}</div>
            <div class="unit-sub">{subtitle}</div>
          </div>
          <div class="header-right">
            {tier_html}
            <div class="traits-txt">{html.escape(traits_str)}</div>
          </div>
        </div>

        <div class="stats-grid">
          <div class="stat-box">
            <span class="stat-lbl">HP</span>
            <span class="stat-val">{unit['hp']}</span>
          </div>
          <div class="stat-box">
            <span class="stat-lbl">VP COST</span>
            <span class="stat-val">{unit['vp']}</span>
          </div>
          <div class="stat-box tl-box">
            <span class="stat-lbl">START TL</span>
            <span class="stat-val">{unit['tl']}</span>
          </div>
        </div>

        <div class="section-lbl">WEAPONS</div>
        <div class="attacks">
          {attacks_html}
        </div>

        <div class="section-lbl">KEY ABILITIES</div>
        <div class="abilities">
          {abilities_html}
        </div>

        {footer_html}
      </div>
      </div>
    </div>
  </div>
</body>
</html>"""


def build_verdict_stamp_html(
    badge: str,
    title: str,
    subtitle: str = "",
    theme_name: str = "gold",
    width: int = 560,
    height: int = 230,
) -> str:
    t = THEMES.get(theme_name, THEMES["gold"])
    sub_html = f'<div class="sub">{format_markup(subtitle, "hl")}</div>' if subtitle else ""
    return f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0;
    width: {width}px; height: {height}px;
    overflow: hidden;
    background: transparent !important;
    font-family: {FONT_STACK};
    -webkit-font-smoothing: antialiased;
  }}
  .stage {{
    width: 100%; height: 100%;
    display: flex; align-items: center; justify-content: center;
    padding: 20px;
  }}
  .stamp-wrap {{
    transform: rotate(-3.5deg);
    filter: drop-shadow(0 0 18px {t['accent_glow']}) drop-shadow(0 10px 20px rgba(0,0,0,0.8));
  }}
  .stamp-frame {{
    padding: 3px;
    background: linear-gradient(135deg, {t['accent']} 0%, {t['accent2']} 100%);
    clip-path: polygon(18px 0, 100% 0, calc(100% - 18px) 100%, 0 100%);
  }}
  .stamp {{
    background: linear-gradient(145deg, {t['bg_top']} 0%, {t['bg_bot']} 100%);
    clip-path: polygon(16px 0, 100% 0, calc(100% - 16px) 100%, 0 100%);
    padding: 14px 34px;
    text-align: center;
    min-width: 440px;
  }}
  .badge {{
    display: inline-block;
    background: {t['badge_bg']};
    color: {t['badge_fg']};
    font-size: 46px;
    font-weight: 900;
    letter-spacing: 3px;
    line-height: 1;
    padding: 8px 26px;
    clip-path: polygon(10px 0, 100% 0, calc(100% - 10px) 100%, 0 100%);
    margin-bottom: 8px;
  }}
  .title {{
    font-size: 26px;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.2;
    text-shadow: 0 2px 8px rgba(0,0,0,0.75);
  }}
  .sub {{
    font-size: 16px;
    font-weight: 700;
    color: {t['accent']};
    margin-top: 3px;
  }}
  .hl {{ color: {t['highlight']}; }}
</style>
</head>
<body>
  <div class="stage">
    <div class="stamp-wrap">
      <div class="stamp-frame">
        <div class="stamp">
          <div class="badge">{html.escape(badge)}</div>
          <div class="title">{format_markup(title, 'hl')}</div>
          {sub_html}
        </div>
      </div>
    </div>
  </div>
</body>
</html>"""


def build_verdict_banner_html(
    title: str,
    eyebrow: str = "",
    subtitle: str = "",
    theme_name: str = "blue",
    width: int = 960,
    height: int = 240,
) -> str:
    t = THEMES.get(theme_name, THEMES["blue"])
    eyebrow_html = f'<div class="eyebrow">{html.escape(eyebrow)}</div>' if eyebrow else ""
    sub_html = f'<div class="subtitle">{format_markup(subtitle, "hl")}</div>' if subtitle else ""
    return f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0;
    width: {width}px; height: {height}px;
    overflow: hidden;
    background: transparent !important;
    font-family: {FONT_STACK};
    -webkit-font-smoothing: antialiased;
  }}
  .stage {{
    width: 100%; height: 100%;
    padding: 20px;
    display: flex; align-items: center; justify-content: center;
  }}
  .wrap {{
    width: 100%;
    filter: drop-shadow(0 0 18px {t['accent_glow']}) drop-shadow(0 10px 22px rgba(0,0,0,0.85));
  }}
  .banner-frame {{
    width: 100%;
    padding: 2.5px;
    background: linear-gradient(90deg, {t['accent']} 0%, {t['accent2']} 50%, {t['accent']} 100%);
    clip-path: polygon(18px 0, 100% 0, calc(100% - 18px) 100%, 0 100%);
  }}
  .banner {{
    width: 100%;
    background: linear-gradient(135deg, {t['bg_top']} 0%, {t['bg_bot']} 100%);
    clip-path: polygon(16px 0, 100% 0, calc(100% - 16px) 100%, 0 100%);
    padding: 16px 32px;
    text-align: center;
    position: relative;
  }}
  .banner::before {{
    content: "";
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 8px;
    background: {t['accent']};
  }}
  .eyebrow {{
    display: inline-block;
    background: {t['accent_soft']};
    border: 1px solid {t['accent']};
    color: {t['accent']};
    font-size: 15px;
    font-weight: 800;
    letter-spacing: 2px;
    padding: 3px 14px;
    margin-bottom: 8px;
  }}
  .title {{
    font-size: 46px;
    font-weight: 900;
    line-height: 1.15;
    color: #ffffff;
    text-shadow: 0 3px 0 rgba(0,0,0,0.85), 0 0 16px rgba(0,0,0,0.65);
  }}
  .hl {{
    color: {t['highlight']};
    text-shadow: 0 3px 0 rgba(0,0,0,0.9), 0 0 18px rgba(255, 224, 102, 0.45);
  }}
  .subtitle {{
    margin-top: 6px;
    font-size: 22px;
    font-weight: 700;
    color: #dce8f5;
  }}
</style>
</head>
<body>
  <div class="stage">
    <div class="wrap">
      <div class="banner-frame">
        <div class="banner">
          {eyebrow_html}
          <div class="title">{format_markup(title, 'hl')}</div>
          {sub_html}
        </div>
      </div>
    </div>
  </div>
</body>
</html>"""


def build_preview_9x16_html(
    bg_path: Path,
    banner_png: Path,
    stamp_png: Path,
    stat_card_png: Path,
    mini_label: str,
    accent_hex: str,
    show_safe_guides: bool = True,
) -> str:
    safe_guide_html = ""
    if show_safe_guides:
        safe_guide_html = """
        <div class="unsafe-right"><span>UI BUTTONS<br/>15%</span></div>
        <div class="unsafe-bottom"><span>TIKTOK / SHOPEE CAPTION &amp; BASKET SAFE MARGIN (25%)</span></div>
        """

    return f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0;
    width: 1080px; height: 1920px;
    overflow: hidden;
    background: #060a10;
    font-family: {FONT_STACK};
  }}
  .canvas {{
    position: relative;
    width: 1080px;
    height: 1920px;
    background-image: url('{bg_path.as_uri()}');
    background-size: cover;
    background-position: center;
  }}
  .top-banner {{
    position: absolute;
    top: 165px;
    left: 44px;
    width: 890px;
  }}
  .mini-slot {{
    position: absolute;
    top: 415px;
    left: 110px;
    width: 720px;
    height: 460px;
    border: 3px dashed rgba(255, 255, 255, 0.34);
    border-radius: 20px;
    background: radial-gradient(circle at center, rgba(255,255,255,0.06) 0%, transparent 72%);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: rgba(255,255,255,0.78);
  }}
  .mini-slot-title {{
    font-size: 30px;
    font-weight: 800;
    letter-spacing: 1px;
    color: {accent_hex};
  }}
  .mini-slot-sub {{
    font-size: 20px;
    margin-top: 8px;
    color: rgba(255,255,255,0.72);
  }}
  .stamp-overlay {{
    position: absolute;
    top: 390px;
    right: 120px;
    width: 390px;
  }}
  .stat-card-overlay {{
    position: absolute;
    top: 885px;
    left: 30px;
    width: 880px;
  }}
  .unsafe-right {{
    position: absolute;
    top: 0; right: 0; bottom: 0;
    width: 162px;
    border-left: 2px dashed rgba(255, 82, 82, 0.55);
    background: rgba(255, 50, 50, 0.08);
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: rgba(255, 130, 130, 0.8);
    font-size: 16px;
    font-weight: 700;
    letter-spacing: 1px;
  }}
  .unsafe-bottom {{
    position: absolute;
    left: 0; right: 0; bottom: 0;
    height: 440px;
    border-top: 2px dashed rgba(255, 82, 82, 0.55);
    background: rgba(255, 50, 50, 0.08);
    display: flex;
    align-items: flex-start;
    justify-content: center;
    padding-top: 16px;
    color: rgba(255, 130, 130, 0.85);
    font-size: 18px;
    font-weight: 700;
    letter-spacing: 1px;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <img class="top-banner" src="{banner_png.as_uri()}" />
    <div class="mini-slot">
      <div class="mini-slot-title">📸 {html.escape(mini_label)}</div>
      <div class="mini-slot-sub">วางรูปโมเดลที่เพ้นท์แล้ว (Cutout PNG) ตรงโซนนี้</div>
    </div>
    <img class="stamp-overlay" src="{stamp_png.as_uri()}" />
    <img class="stat-card-overlay" src="{stat_card_png.as_uri()}" />
    {safe_guide_html}
  </div>
</body>
</html>"""


def generate_reel01_preset(db: dict[str, Any]) -> list[Path]:
    generated: list[Path] = []
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Gundam Vidar Stat Card (ST01-U06)
    vidar = find_unit(db, "ST01-U06")
    vidar_card = OUT_DIR / "stat-card-ST01-U06-gundam-vidar.png"
    render_html_to_png(
        build_stat_card_html(
            vidar,
            theme_name="blue",
            tier="S-TIER",
            verdict_note="เริ่ม [[TL 1]] ขยับไวมาก · ยิงปืนพกเบิ้ลฟรี [[TL 0]] · ฟันเบิร์สต์เซเบอร์ทอย [[8 เต๋า]]!",
            width=940,
            height=605,
        ),
        vidar_card,
        width=940,
        height=605,
    )
    generated.append(vidar_card)

    # 2. Char's Zaku II Stat Card (ST01-U04)
    char_zaku = find_unit(db, "ST01-U04")
    char_card = OUT_DIR / "stat-card-ST01-U04-chars-zaku-ii.png"
    render_html_to_png(
        build_stat_card_html(
            char_zaku,
            theme_name="crimson",
            tier="#1 S-TIER",
            verdict_note="แดชไกลขึ้น [[+1 ช่อง]] · เช็คเมต [[ลบอัปเกรดทิ้ง]] · ฮีตฮอว์ก [[TL 2 แปะ Fracture]]!",
            width=940,
            height=665,
        ),
        char_card,
        width=940,
        height=665,
    )
    generated.append(char_card)

    # 3. Verdict Stamps (Transparent PNGs)
    stamps = [
        (
            OUT_DIR / "verdict-stamp-s-tier.png",
            "S-TIER",
            "ตัวเมต้าโกงเกินกล่องเริ่มต้น!",
            "ST01 STARTER SET",
            "gold",
        ),
        (
            OUT_DIR / "verdict-stamp-top1-crimson.png",
            "#1 META",
            "ติดทุกเด็คแข่ง · ลบอัปเกรดได้!",
            "CHAR'S ZAKU II · ST01-U04",
            "crimson",
        ),
    ]
    for path, badge, title, sub, theme in stamps:
        render_html_to_png(
            build_verdict_stamp_html(badge, title, sub, theme_name=theme),
            path,
            width=560,
            height=230,
        )
        generated.append(path)

    # 4. Hook, Proof & CTA Verdict Banners (Transparent PNGs)
    banners = [
        (
            OUT_DIR / "verdict-01-hook-2-stier.png",
            "GUNDAM ASSEMBLE · STARTER SET 01",
            "5 ซม. สวยไม่พอ — ดันใส่ [[2 ตัว S-TIER]]!",
            "ปกติกล่องเริ่มต้นให้ตัวฝึกเล่น... แต่กล่องนี้โกงจัด!",
            "blue",
        ),
        (
            OUT_DIR / "verdict-02-vidar-burst.png",
            "GUNDAM VIDAR · ST01-U06",
            "BURST SABER: ทอย [[8 เต๋า]] จุกๆ!",
            "เริ่ม [[TL 1]] + ยิงปืนพกเบิ้ลฟรี [[TL 0]] ไม่ต้องเสียเทิร์นชาร์จ",
            "blue",
        ),
        (
            OUT_DIR / "verdict-03-char-fracture.png",
            "CHAR'S ZAKU II · ST01-U04",
            "ลบอัปเกรดทิ้ง + [[TL 2 แปะ FRACTURE]]!",
            "แดชไกลกว่าเดิม +1 ช่อง · เปิดทางให้วิดาร์ปิดเกมในเทิร์นเดียว",
            "crimson",
        ),
        (
            OUT_DIR / "verdict-04-debate-cta.png",
            "คอมเมนต์มาคุยกัน 👇",
            "[[วิดาร์]] vs [[แซ็คชาร์]] เลือกปั้นตัวไหนก่อน?",
            "กล่อง [[ST01]] + ซองด้าน ปักตะกร้าไว้ให้ด้านล่างแล้ว!",
            "gold",
        ),
    ]
    for path, eyebrow, title, sub, theme in banners:
        render_html_to_png(
            build_verdict_banner_html(title, eyebrow=eyebrow, subtitle=sub, theme_name=theme),
            path,
            width=960,
            height=240,
        )
        generated.append(path)

    # 5. Full 9:16 Safe-Zone Composite Previews (shows exact photo placement!)
    blue_bg = BG_DIR / "bg-tactical-blue-9x16.jpg"
    crimson_bg = BG_DIR / "bg-tactical-crimson-9x16.jpg"
    if blue_bg.exists():
        prev_vidar = PREVIEW_DIR / "preview-9x16-vidar.png"
        render_html_to_png(
            build_preview_9x16_html(
                bg_path=blue_bg,
                banner_png=OUT_DIR / "verdict-02-vidar-burst.png",
                stamp_png=OUT_DIR / "verdict-stamp-s-tier.png",
                stat_card_png=vidar_card,
                mini_label="GUNDAM VIDAR (PAINTED MINI)",
                accent_hex="#38d9f5",
            ),
            prev_vidar,
            width=1080,
            height=1920,
            transparent=False,
        )
        generated.append(prev_vidar)

    if crimson_bg.exists():
        prev_char = PREVIEW_DIR / "preview-9x16-chars-zaku.png"
        render_html_to_png(
            build_preview_9x16_html(
                bg_path=crimson_bg,
                banner_png=OUT_DIR / "verdict-03-char-fracture.png",
                stamp_png=OUT_DIR / "verdict-stamp-top1-crimson.png",
                stat_card_png=char_card,
                mini_label="CHAR'S ZAKU II (PAINTED MINI)",
                accent_hex="#ff473d",
            ),
            prev_char,
            width=1080,
            height=1920,
            transparent=False,
        )
        generated.append(prev_char)

    return generated


def generate_beg_ep01_preset(db: dict[str, Any]) -> list[Path]:
    generated: list[Path] = []

    # 1. Iconic Cross-Era ST01 Stat Cards (Wing Zero EW + Barbatos Lupus Rex)
    wing = find_unit(db, "ST01-U02")
    wing_card = OUT_DIR / "stat-card-ST01-U02-wing-zero.png"
    render_html_to_png(
        build_stat_card_html(
            wing,
            theme_name="blue",
            tier="ST01 ICON",
            verdict_note="วิงซีโร่ — ยิงบีมกว้าง 9 ช่อง + คริออก 7+!",
            width=940,
            height=665,
        ),
        wing_card,
        width=940,
        height=665,
    )
    generated.append(wing_card)

    barbatos = find_unit(db, "ST01-U03")
    barbatos_card = OUT_DIR / "stat-card-ST01-U03-barbatos.png"
    render_html_to_png(
        build_stat_card_html(
            barbatos,
            theme_name="crimson",
            tier="ST01 ICON",
            verdict_note="บาร์บาทอส — ยิ่งเจ็บยิ่งตีแรง + ดึงศัตรูมาฟัน!",
            width=940,
            height=665,
        ),
        barbatos_card,
        width=940,
        height=665,
    )
    generated.append(barbatos_card)

    # 2. Beginner EP 1 Stamps (Transparent PNGs)
    stamps = [
        (
            OUT_DIR / "beg-ep01-stamp-5cm.png",
            "5 CM",
            "ต่อสแนปฟิตไม่ต้องใช้กาว!",
            "SNAP-FIT GUNPLA MINI",
            "blue",
        ),
        (
            OUT_DIR / "beg-ep01-stamp-2player.png",
            "2 PLAYERS",
            "6 หุ่น + บอร์ด + 18 การ์ดครบ!",
            "STARTER SET 01 · ST01",
            "gold",
        ),
    ]
    for path, badge, title, sub, theme in stamps:
        render_html_to_png(
            build_verdict_stamp_html(badge, title, sub, theme_name=theme),
            path,
            width=560,
            height=230,
        )
        generated.append(path)

    # 3. Beginner EP 1 4-Block Storyline Banners (Transparent PNGs)
    banners = [
        (
            OUT_DIR / "beg-ep01-01-hook.png",
            "GUNDAM ASSEMBLE · BEGINNER EP 01",
            "กันพลา 5 ซม. [[ไม่ได้มีไว้ตั้งโชว์!]]",
            "เอามาจัดทีมตีกันบนกระดานได้จริงจาก [[BANDAI]]!",
            "blue",
        ),
        (
            OUT_DIR / "beg-ep01-02-what-is.png",
            "GUNPLA × TABLETOP GAME",
            "ต่อไม่ใช้กาว · [[บอร์ด 6 เหลี่ยม · 3v3]]",
            "จัดทีม 3 ต่อ 3 ยิงกันด้วยลูกเต๋า [[D10]] + การ์ดแทคติก!",
            "blue",
        ),
        (
            OUT_DIR / "beg-ep01-03-crossera.png",
            "CROSS-ERA DREAM MATCH",
            "[[รวมหุ่นข้ามภาค]] บนโต๊ะเดียวกัน!",
            "[[Barbatos]] vs [[Wing Zero]] vs [[Char's Zaku II]]!",
            "crimson",
        ),
        (
            OUT_DIR / "beg-ep01-04-cta.png",
            "STARTER SET 01 [ST01] 👇",
            "1 กล่อง [[6 หุ่น เล่นได้ 2 คน!]]",
            "อยากเอาหุ่นภาคไหนมาตีกันก่อน? [[คอมเมนต์บอกหน่อย!]]",
            "gold",
        ),
    ]
    for path, eyebrow, title, sub, theme in banners:
        render_html_to_png(
            build_verdict_banner_html(title, eyebrow=eyebrow, subtitle=sub, theme_name=theme),
            path,
            width=960,
            height=240,
        )
        generated.append(path)

    # 4. Full 9:16 Safe-Zone Previews for EP 1 (Blue Opening + Crimson Mid-Re-Hook)
    blue_bg = BG_DIR / "bg-tactical-blue-9x16.jpg"
    crimson_bg = BG_DIR / "bg-tactical-crimson-9x16.jpg"
    if blue_bg.exists():
        prev_blue = PREVIEW_DIR / "preview-9x16-beg-ep01-blue.png"
        render_html_to_png(
            build_preview_9x16_html(
                bg_path=blue_bg,
                banner_png=OUT_DIR / "beg-ep01-01-hook.png",
                stamp_png=OUT_DIR / "beg-ep01-stamp-5cm.png",
                stat_card_png=wing_card,
                mini_label="PAINTED 5CM ST01 MINI (NEXT TO COIN/FINGER)",
                accent_hex="#38d9f5",
            ),
            prev_blue,
            width=1080,
            height=1920,
            transparent=False,
        )
        generated.append(prev_blue)

    if crimson_bg.exists():
        prev_crimson = PREVIEW_DIR / "preview-9x16-beg-ep01-crimson.png"
        render_html_to_png(
            build_preview_9x16_html(
                bg_path=crimson_bg,
                banner_png=OUT_DIR / "beg-ep01-03-crossera.png",
                stamp_png=OUT_DIR / "beg-ep01-stamp-2player.png",
                stat_card_png=barbatos_card,
                mini_label="CROSS-ERA MATCHUP (BARBATOS / CHAR / WING)",
                accent_hex="#ff473d",
            ),
            prev_crimson,
            width=1080,
            height=1920,
            transparent=False,
        )
        generated.append(prev_crimson)

    return generated


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate transparent Gundam Assemble Stat Card & Verdict PNG overlays."
    )
    parser.add_argument(
        "--preset",
        choices=["reel01", "beg_ep01"],
        help="Generate a complete preset pack of overlays + 9:16 previews.",
    )
    parser.add_argument(
        "--unit",
        help="Unit ID (e.g. ST01-U06) or partial name from master_database.json.",
    )
    parser.add_argument(
        "--theme",
        choices=list(THEMES.keys()),
        default="blue",
        help="HUD color theme (default: blue).",
    )
    parser.add_argument("--tier", help="Optional Tier pill on Stat Card (e.g. S-TIER).")
    parser.add_argument("--note", help="Optional Thai/English takeaway footer on Stat Card.")
    parser.add_argument(
        "--verdict-style",
        choices=["stamp", "banner"],
        help="Generate a standalone Verdict Stamp or Hook/Proof Banner.",
    )
    parser.add_argument("--badge", default="S-TIER", help="Big stamp text for --verdict-style stamp.")
    parser.add_argument("--eyebrow", default="", help="Small top tag for --verdict-style banner.")
    parser.add_argument("--title", help="Main headline (wrap power words in [[...]]).")
    parser.add_argument("--subtitle", default="", help="Secondary line (wrap power words in [[...]]).")
    parser.add_argument("--out", help="Custom output PNG path.")
    parser.add_argument(
        "--list-units",
        action="store_true",
        help="List all available unit IDs and names from master_database.json.",
    )

    args = parser.parse_args()
    db = load_database()

    if args.list_units:
        for u in db["units"]:
            print(f"{u['id']:10s} | {u['name']} ({u.get('model_number', '-')}) — HP {u['hp']} / VP {u['vp']} / TL {u['tl']}")
        return

    if args.preset == "reel01":
        files = generate_reel01_preset(db)
        print(f"Generated {len(files)} Reel #1 overlays & previews:")
        for f in files:
            print(f"  - {f.relative_to(ROOT_DIR)} ({f.stat().st_size:,} bytes)")
        return

    if args.preset == "beg_ep01":
        files = generate_beg_ep01_preset(db)
        print(f"Generated {len(files)} Beginner EP 1 overlays & previews:")
        for f in files:
            print(f"  - {f.relative_to(ROOT_DIR)} ({f.stat().st_size:,} bytes)")
        return

    if args.unit:
        unit = find_unit(db, args.unit)
        slug = re.sub(r"[^a-z0-9]+", "-", unit["name"].lower()).strip("-")
        out_path = Path(args.out) if args.out else OUT_DIR / f"stat-card-{unit['id']}-{slug}.png"
        height = 670 if len(unit.get("abilities", [])) >= 3 else 605
        render_html_to_png(
            build_stat_card_html(
                unit,
                theme_name=args.theme,
                tier=args.tier,
                verdict_note=args.note,
                width=940,
                height=height,
            ),
            out_path,
            width=940,
            height=height,
        )
        print(f"Generated Stat Card: {out_path} ({out_path.stat().st_size:,} bytes)")
        return

    if args.verdict_style:
        if not args.title:
            parser.error("--title is required with --verdict-style")
        out_path = Path(args.out) if args.out else OUT_DIR / f"verdict-{args.verdict_style}.png"
        if args.verdict_style == "stamp":
            render_html_to_png(
                build_verdict_stamp_html(
                    badge=args.badge,
                    title=args.title,
                    subtitle=args.subtitle,
                    theme_name=args.theme,
                ),
                out_path,
                width=560,
                height=230,
            )
        else:
            render_html_to_png(
                build_verdict_banner_html(
                    title=args.title,
                    eyebrow=args.eyebrow,
                    subtitle=args.subtitle,
                    theme_name=args.theme,
                ),
                out_path,
                width=960,
                height=240,
            )
        print(f"Generated Verdict Overlay: {out_path} ({out_path.stat().st_size:,} bytes)")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
