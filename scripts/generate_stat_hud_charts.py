"""
Gundam Assemble — Statistical HUD Charts & Channel Branding Generator
=====================================================================
Renders crisp HarfBuzz/Chromium HTML+SVG charts and branding assets using
Microsoft Edge headless (ZERO Pillow `draw.text()` per AGENTS.md Section 4).

Reads live verified numbers strictly from:
- `database/analytics/unit_stats_report.json`
- `database/analytics/st01_25vp_squads.json`

Outputs (7 PNGs):
9:16 Transparent Band-2 Overlays (`X: 85-875 px`, `Y: 485-1065 px`):
  1. assets/analytics-charts/ep07-s03-tl3-compare-9x16.png
  2. assets/analytics-charts/ep07-s04-epic-shot-dist-9x16.png
  3. assets/analytics-charts/ep07-s06-st01-scatter-9x16.png
16:9 Studio Charts (Long-Form #1 `Videos` tab):
  4. assets/analytics-charts/st01-master-scatter-16x9.png
  5. assets/analytics-charts/st01-vidar-handguns-vs-saber-16x9.png
Channel Branding (`@tk.tabletop`):
  6. assets/channel-branding/tk-tabletop-avatar.png (800x800)
  7. assets/channel-branding/tk-tabletop-banner.png (2560x1440; text inside 1546x423 safe box)
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parents[1]
REPORT_PATH = ROOT_DIR / "database" / "analytics" / "unit_stats_report.json"
SQUADS_PATH = ROOT_DIR / "database" / "analytics" / "st01_25vp_squads.json"
CHARTS_DIR = ROOT_DIR / "assets" / "analytics-charts"
BRAND_DIR = ROOT_DIR / "assets" / "channel-branding"
FONTS_DIR = ROOT_DIR / "assets" / "fonts"

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]


def find_browser() -> Path:
    for p in EDGE_CANDIDATES:
        if p.exists():
            return p
    raise FileNotFoundError("Microsoft Edge or Chrome not found.")


def font_face_css() -> str:
    kanit_eb = (FONTS_DIR / "Kanit-ExtraBold.ttf").resolve().as_uri()
    kanit_b = (FONTS_DIR / "Kanit-Bold.ttf").resolve().as_uri()
    prompt_sb = (FONTS_DIR / "Prompt-SemiBold.ttf").resolve().as_uri()
    return f"""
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
    """


def base_page_shell(
    *,
    width: int,
    height: int,
    body_html: str,
    extra_css: str = "",
    transparent: bool = False,
) -> str:
    bg = "transparent !important" if transparent else "#070b12"
    return f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8" />
<style>
  {font_face_css()}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {width}px;
    height: {height}px;
    overflow: hidden;
    background: {bg};
    color: #f8fafc;
    font-family: 'PromptSB', sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .hud-card-9x16 {{
    position: absolute;
    left: 85px;
    top: 485px;
    width: 790px;
    height: 580px;
    border-radius: 22px;
    background: linear-gradient(155deg, rgba(11, 18, 30, 0.94) 0%, rgba(7, 12, 22, 0.96) 100%);
    border: 1.5px solid rgba(56, 189, 248, 0.42);
    box-shadow: 0 22px 48px rgba(0, 0, 0, 0.65), inset 0 1px 0 rgba(255, 255, 255, 0.12);
    padding: 26px 28px 22px 28px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .eyebrow {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-family: 'KanitB', sans-serif;
    font-size: 16px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #38bdf8;
    line-height: 1.3;
  }}
  .eyebrow-dot {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #38bdf8;
    box-shadow: 0 0 10px #38bdf8;
  }}
  .card-title {{
    font-family: 'KanitEB', sans-serif;
    font-size: 32px;
    line-height: 1.28;
    color: #ffffff;
    margin-top: 6px;
  }}
  .gold {{ color: #f5b841; }}
  .cyan {{ color: #38bdf8; }}
  .coral {{ color: #ff6b63; }}
  .green {{ color: #34d399; }}
  .muted {{ color: #94a3b8; }}
  .card-footer {{
    border-top: 1px solid rgba(148, 163, 184, 0.22);
    padding-top: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 14px;
    color: #94a3b8;
    line-height: 1.35;
  }}
  .studio-16x9 {{
    position: relative;
    width: 1920px;
    height: 1080px;
    background:
      radial-gradient(circle at 15% 18%, rgba(56, 189, 248, 0.14), transparent 40%),
      radial-gradient(circle at 86% 80%, rgba(245, 184, 65, 0.11), transparent 42%),
      linear-gradient(145deg, #060a11 0%, #0b1322 52%, #070d18 100%);
    padding: 58px 72px 48px 72px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .grid-overlay {{
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(rgba(56, 189, 248, 0.04) 1px, transparent 1px),
      linear-gradient(90deg, rgba(56, 189, 248, 0.04) 1px, transparent 1px);
    background-size: 64px 64px;
    pointer-events: none;
  }}
  {extra_css}
</style>
</head>
<body>
{body_html}
</body>
</html>
"""


def render_html_to_png(browser: Path, html: str, out_path: Path, width: int, height: int, transparent: bool) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_chart_"))
    try:
        html_file = tmp_dir / "chart.html"
        profile_dir = tmp_dir / "profile"
        html_file.write_text(html, encoding="utf-8")
        cmd = [
            str(browser),
            "--headless",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={profile_dir}",
            f"--window-size={width},{height}",
            "--force-device-scale-factor=1",
            "--allow-file-access-from-files",
            f"--screenshot={out_path.resolve()}",
            html_file.as_uri(),
        ]
        if transparent:
            cmd.insert(6, "--default-background-color=00000000")
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
        if res.returncode != 0 or not out_path.exists():
            raise RuntimeError(f"Edge render failed for {out_path.name}: {res.stderr}")
        print(f"Rendered {out_path.relative_to(ROOT_DIR)} ({width}x{height}, {out_path.stat().st_size:,} bytes)")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def find_scenario(report: dict[str, Any], uid: str, substring: str) -> dict[str, Any]:
    for s in report["st01_named_scenarios"][uid]:
        if substring in s["label"]:
            return s
    raise KeyError(f"Scenario containing {substring!r} not found under {uid}")


def build_ep07_s03_tl3_compare(report: dict[str, Any]) -> str:
    rx_saber = find_scenario(report, "ST01-U01", "Beam Saber (Base 6d)")
    epyon_base = find_scenario(report, "ST01-U05", "Beam Sword (Base 7d, TL3)")
    epyon_buff = find_scenario(report, "ST01-U05", "Exploit Weakness (9d, TL3)")

    rows = [
        ("RX-78-2 · Beam Saber", "6 เต๋า · ติดคริ +2 ดาเมจ", rx_saber, "#f5b841", "rgba(245,184,65,0.20)"),
        ("Epyon · Beam Sword (ปกติ)", "7 เต๋า · ติดคริ +1 ดาเมจ (สูสีเท่ากัน!)", epyon_base, "#38bdf8", "rgba(56,189,248,0.18)"),
        ("Epyon (เมื่อเป้าติดดีบัฟ)", "9 เต๋า · สกิล Exploit Weakness", epyon_buff, "#ff6b63", "rgba(255,107,99,0.20)"),
    ]
    max_ed = max(r[2]["expected_damage"] for r in rows) * 1.18
    ed_gap = epyon_buff["expected_damage"] - rx_saber["expected_damage"]
    trials_k = f"{report['trials']:,}"

    bars_html = []
    for title, sub, sc, color, glow in rows:
        pct = min(100.0, sc["expected_damage"] / max_ed * 100.0)
        bars_html.append(f"""
        <div class="cmp-row">
          <div class="cmp-meta">
            <div>
              <div class="cmp-name">{title}</div>
              <div class="cmp-sub">{sub}</div>
            </div>
            <div class="avg-badge" style="border-color:{color};">
              <span class="ab-lbl">เฉลี่ย</span>
              <span class="ab-val" style="color:{color};">{sc['expected_damage']:.1f}</span>
              <span class="ab-unit">ดาเมจ</span>
            </div>
          </div>
          <div class="bar-track">
            <div class="bar-fill" style="width:{pct:.1f}%; background:linear-gradient(90deg, {glow}, {color}); box-shadow:0 0 18px {glow};">
              <span class="bar-tag">{sc['expected_damage']:.1f} ดาเมจ</span>
            </div>
          </div>
        </div>
        """)

    extra_css = """
    .cmp-list { display: flex; flex-direction: column; gap: 22px; margin: 10px 0 6px; }
    .cmp-meta { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; gap: 12px; }
    .cmp-name { font-family: 'KanitB', sans-serif; font-size: 23px; color: #f8fafc; line-height: 1.28; }
    .cmp-sub { font-size: 15.5px; color: #cbd5e1; line-height: 1.35; margin-top: 2px; }
    .avg-badge {
      display: flex;
      align-items: baseline;
      gap: 6px;
      background: rgba(15, 23, 42, 0.92);
      border: 1.5px solid rgba(148, 163, 184, 0.35);
      border-radius: 12px;
      padding: 6px 14px;
      flex-shrink: 0;
    }
    .ab-lbl { font-size: 14px; color: #94a3b8; }
    .ab-val { font-family: 'KanitEB', sans-serif; font-size: 28px; line-height: 1.1; }
    .ab-unit { font-size: 13px; color: #cbd5e1; }
    .bar-track {
      height: 36px;
      width: 100%;
      background: rgba(30, 41, 59, 0.72);
      border-radius: 10px;
      overflow: hidden;
      border: 1px solid rgba(148, 163, 184, 0.16);
    }
    .bar-fill {
      height: 100%;
      border-radius: 9px;
      display: flex;
      align-items: center;
      justify-content: flex-end;
      padding-right: 12px;
    }
    .bar-tag { font-family: 'KanitB', sans-serif; font-size: 15px; color: #07101b; white-space: nowrap; }
    .callout-strip {
      background: rgba(255, 107, 99, 0.12);
      border: 1px solid rgba(255, 107, 99, 0.45);
      border-radius: 12px;
      padding: 12px 16px;
      font-size: 17.5px;
      line-height: 1.42;
      color: #fecaca;
      text-align: center;
    }
    """

    body = f"""
    <div class="hud-card-9x16">
      <div>
        <div class="eyebrow"><span class="eyebrow-dot"></span>เทียบอาวุธที่จ่าย 3 TIMELINE เท่ากัน</div>
        <div class="card-title">Beam Saber ปู่ vs <span class="coral">Epyon</span> ใครฟันแรงกว่า?</div>
      </div>
      <div class="cmp-list">
        {''.join(bars_html)}
      </div>
      <div class="callout-strip">
        ปกติฟันเท่ากันเป๊ะ — แต่พอเป้าติดดีบัฟ <strong style="color:#fff">Epyon แรงแซงทันที +{ed_gap:.1f} ดาเมจ!</strong>
      </div>
      <div class="card-footer">
        <span>จำลอง {trials_k} รอบ | D10: ออก 4+ เข้า · 9–10 ติดคริ</span>
        <span>@tk.tabletop Data Lab</span>
      </div>
    </div>
    """
    return base_page_shell(width=1080, height=1920, body_html=body, extra_css=extra_css, transparent=True)


def build_ep07_s04_epic_shot_dist(report: dict[str, Any]) -> str:
    epic11 = find_scenario(report, "ST01-U01", "Epic Shot (+2 Allies = 11d)")
    epic14 = find_scenario(report, "ST01-U01", "Limiter Release = 14d")

    xs = list(range(3, 17))
    max_p = max(
        max(epic11["dist"].get(str(x), 0.0) for x in xs),
        max(epic14["dist"].get(str(x), 0.0) for x in xs),
    ) * 1.15

    svg_w, svg_h = 730, 250
    pad_l, pad_r, pad_t, pad_b = 46, 18, 28, 38
    plot_w = svg_w - pad_l - pad_r
    plot_h = svg_h - pad_t - pad_b
    group_w = plot_w / len(xs)

    bars_svg = []
    for frac in (0.0, 0.5, 1.0):
        y = pad_t + plot_h * (1 - frac)
        lbl = f"{max_p * frac * 100:.0f}%"
        bars_svg.append(f'<line x1="{pad_l}" y1="{y:.1f}" x2="{svg_w-pad_r}" y2="{y:.1f}" stroke="rgba(148,163,184,0.18)" stroke-width="1"/>')
        bars_svg.append(f'<text x="{pad_l-8}" y="{y+5:.1f}" fill="#94a3b8" font-size="13" text-anchor="end" font-family="PromptSB">{lbl}</text>')

    for idx, x in enumerate(xs):
        gx = pad_l + idx * group_w
        p11 = epic11["dist"].get(str(x), 0.0)
        p14 = epic14["dist"].get(str(x), 0.0)
        h11 = (p11 / max_p) * plot_h
        h14 = (p14 / max_p) * plot_h
        bw = group_w * 0.36
        kill_fill_14 = "#f5b841" if x >= 12 else "#38bdf8"
        bars_svg.append(f'<rect x="{gx + 3:.1f}" y="{pad_t + plot_h - h11:.1f}" width="{bw:.1f}" height="{max(1.5, h11):.1f}" rx="3" fill="rgba(148,163,184,0.58)"/>')
        bars_svg.append(f'<rect x="{gx + 3 + bw + 2:.1f}" y="{pad_t + plot_h - h14:.1f}" width="{bw:.1f}" height="{max(1.5, h14):.1f}" rx="3" fill="{kill_fill_14}"/>')
        bars_svg.append(f'<text x="{gx + group_w/2:.1f}" y="{svg_h - 12}" fill="{"#f5b841" if x >= 12 else "#cbd5e1"}" font-size="14" font-family="KanitB" text-anchor="middle">{x}</text>')

    idx_12 = xs.index(12)
    tx = pad_l + idx_12 * group_w
    bars_svg.append(f'<line x1="{tx:.1f}" y1="{pad_t - 4}" x2="{tx:.1f}" y2="{pad_t + plot_h}" stroke="#ff6b63" stroke-width="2.5" stroke-dasharray="6,4"/>')
    bars_svg.append(f'<rect x="{tx - 54:.1f}" y="{pad_t - 26}" width="108" height="24" rx="6" fill="#ff6b63"/>')
    bars_svg.append(f'<text x="{tx:.1f}" y="{pad_t - 9}" fill="#07101b" font-size="13.5" font-family="KanitEB" text-anchor="middle">HP 12 ดับ!</text>')

    extra_css = """
    .kpi-row { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 8px; }
    .kpi-box {
      background: rgba(15, 23, 42, 0.88);
      border: 1.5px solid rgba(148, 163, 184, 0.28);
      border-radius: 14px;
      padding: 10px 16px;
      text-align: center;
    }
    .kpi-box.gold-box { border-color: rgba(245, 184, 65, 0.65); background: rgba(245, 184, 65, 0.11); }
    .kpi-lbl { font-family: 'KanitB', sans-serif; font-size: 16px; color: #e2e8f0; line-height: 1.3; }
    .kpi-val { font-family: 'KanitEB', sans-serif; font-size: 38px; line-height: 1.15; margin: 2px 0; }
    .kpi-sub { font-size: 13.5px; color: #cbd5e1; line-height: 1.3; }
    .legend { display: flex; gap: 22px; justify-content: center; font-size: 14.5px; color: #cbd5e1; margin-top: 2px; }
    .lg-dot { display: inline-block; width: 12px; height: 12px; border-radius: 3px; margin-right: 6px; vertical-align: middle; }
    .risk-bar {
      background: rgba(255, 107, 99, 0.12);
      border: 1px solid rgba(255, 107, 99, 0.45);
      border-radius: 12px;
      padding: 10px 14px;
      font-size: 16.5px;
      line-height: 1.38;
      color: #fecaca;
      text-align: center;
    }
    """

    body = f"""
    <div class="hud-card-9x16">
      <div>
        <div class="eyebrow"><span class="eyebrow-dot"></span>การ์ด EPIC SHOT · เทียบโอกาสยิงตัว HP 12 (เช่น CHAR) ดับในนัดเดียว</div>
        <div class="card-title">ปืน <span class="gold">11 เต๋า vs 14 เต๋า</span> โอกาส One-Shot ต่างกันกี่ %?</div>
      </div>
      <div class="kpi-row">
        <div class="kpi-box">
          <div class="kpi-lbl">11 เต๋า (Epic Shot + เพื่อน 2 ตัว)</div>
          <div class="kpi-val cyan">{epic11['p_kill_12hp']*100:.1f}%</div>
          <div class="kpi-sub">โอกาสยิง HP 12 ดับ · เฉลี่ย {epic11['expected_damage']:.1f} ดาเมจ</div>
        </div>
        <div class="kpi-box gold-box">
          <div class="kpi-lbl">14 เต๋า (+ การ์ด Limiter Release)</div>
          <div class="kpi-val gold">{epic14['p_kill_12hp']*100:.1f}%</div>
          <div class="kpi-sub">โอกาสยิง HP 12 ดับ · เฉลี่ย {epic14['expected_damage']:.1f} ดาเมจ</div>
        </div>
      </div>
      <svg width="{svg_w}" height="{svg_h}" viewBox="0 0 {svg_w} {svg_h}" style="margin: 0 auto; display:block;">
        {''.join(bars_svg)}
      </svg>
      <div class="legend">
        <span><span class="lg-dot" style="background:rgba(148,163,184,0.65)"></span>11 เต๋า</span>
        <span><span class="lg-dot" style="background:#38bdf8"></span>14 เต๋า (ไม่ดับ)</span>
        <span><span class="lg-dot" style="background:#f5b841"></span>14 เต๋า (ยิง HP 12 ดับ!)</span>
      </div>
      <div class="risk-bar">
        ต้องใช้ 2 การ์ด + เพื่อนยืนกระจุก 3 ตัว → เสี่ยงโดน <strong style="color:#fff">Wing Zero กวาดทั้งทีม!</strong>
      </div>
      <div class="card-footer">
        <span>จำลอง {report['trials']:,} รอบ | D10: ออก 4+ เข้า · 9–10 ติดคริ (+2 ดาเมจ)</span>
        <span>@tk.tabletop Data Lab</span>
      </div>
    </div>
    """
    return base_page_shell(width=1080, height=1920, body_html=body, extra_css=extra_css, transparent=True)


def st01_scatter_svg(
    st01_units: list[dict[str, Any]],
    width: int,
    height: int,
    highlight_id: str = "ST01-U01",
    compact: bool = True,
) -> str:
    pad_l, pad_r, pad_t, pad_b = (68, 36, 30, 56) if compact else (84, 54, 38, 70)
    pw = width - pad_l - pad_r
    ph = height - pad_t - pad_b

    xs = [u["hp_per_vp"] for u in st01_units]
    ys = [u["best_base_ed_per_tl"] for u in st01_units]
    x_min, x_max = 1.25, 1.98
    y_min, y_max = 1.25, 2.15

    def sx(v: float) -> float:
        return pad_l + (v - x_min) / (x_max - x_min) * pw

    def sy(v: float) -> float:
        return pad_t + ph - (v - y_min) / (y_max - y_min) * ph

    avg_x = sum(xs) / len(xs)
    avg_y = sum(ys) / len(ys)

    short_labels = {
        "ST01-U01": ("RX-78-2", -8, -42 if compact else -46, "middle"),
        "ST01-U02": ("Wing Zero", 16, -12, "start"),
        "ST01-U03": ("Barbatos", 0, 28 if compact else 32, "middle"),
        "ST01-U04": ("Char Zaku", 16, 2, "start"),
        "ST01-U05": ("Epyon EW", -16, 2, "end"),
        "ST01-U06": ("Vidar", 14, 18 if compact else 14, "start"),
    }
    colors = {
        "ST01-U01": "#f5b841",
        "ST01-U02": "#38bdf8",
        "ST01-U03": "#fb923c",
        "ST01-U04": "#ff6b63",
        "ST01-U05": "#e879f9",
        "ST01-U06": "#34d399",
    }

    parts = []
    # Quadrant background tint (Top-Right = Elite Value)
    parts.append(
        f'<rect x="{sx(avg_x):.1f}" y="{pad_t}" width="{width-pad_r-sx(avg_x):.1f}" height="{sy(avg_y)-pad_t:.1f}" '
        f'fill="rgba(52, 211, 153, 0.08)" rx="4"/>'
    )
    if compact:
        parts.append(
            f'<text x="{sx(avg_x)+10:.1f}" y="{pad_t+20}" fill="#34d399" font-size="13" '
            f'font-family="KanitB" text-anchor="start">อึด + แรงคุ้มสุด</text>'
        )
    else:
        parts.append(
            f'<text x="{width-pad_r-10}" y="{pad_t+20}" fill="#34d399" font-size="15" '
            f'font-family="KanitB" text-anchor="end">อึด + แรงคุ้มสุด (S/A Zone)</text>'
        )

    # Grid lines
    for xv in (1.3, 1.5, 1.7, 1.9):
        px = sx(xv)
        parts.append(f'<line x1="{px:.1f}" y1="{pad_t}" x2="{px:.1f}" y2="{pad_t+ph}" stroke="rgba(148,163,184,0.16)"/>')
        parts.append(f'<text x="{px:.1f}" y="{pad_t+ph+24}" fill="#94a3b8" font-size="{"13" if compact else "15"}" font-family="PromptSB" text-anchor="middle">{xv:.1f}</text>')
    for yv in (1.3, 1.5, 1.7, 1.9, 2.1):
        py = sy(yv)
        parts.append(f'<line x1="{pad_l}" y1="{py:.1f}" x2="{pad_l+pw}" y2="{py:.1f}" stroke="rgba(148,163,184,0.16)"/>')
        parts.append(f'<text x="{pad_l-12}" y="{py+5:.1f}" fill="#94a3b8" font-size="{"13" if compact else "15"}" font-family="PromptSB" text-anchor="end">{yv:.1f}</text>')

    # Mean dashed crosshairs
    parts.append(f'<line x1="{sx(avg_x):.1f}" y1="{pad_t}" x2="{sx(avg_x):.1f}" y2="{pad_t+ph}" stroke="rgba(255,255,255,0.30)" stroke-dasharray="6,5" stroke-width="1.5"/>')
    parts.append(f'<line x1="{pad_l}" y1="{sy(avg_y):.1f}" x2="{pad_l+pw}" y2="{sy(avg_y):.1f}" stroke="rgba(255,255,255,0.30)" stroke-dasharray="6,5" stroke-width="1.5"/>')

    # Axis titles
    x_title = "ความคุ้ม HP (HP ต่อ 1 VP)" if compact else "HP / VP (ความอึดต่อแต้มทีม)"
    y_title = "ดาเมจเฉลี่ยต่อ 1 Timeline" if compact else "Best Base ED / TL"
    parts.append(f'<text x="{pad_l+pw/2:.1f}" y="{height-8}" fill="#cbd5e1" font-size="{"15" if compact else "18"}" font-family="KanitB" text-anchor="middle">{x_title}</text>')
    parts.append(f'<text transform="translate(20,{pad_t+ph/2:.1f}) rotate(-90)" fill="#cbd5e1" font-size="{"15" if compact else "18"}" font-family="KanitB" text-anchor="middle">{y_title}</text>')

    # Points
    for u in st01_units:
        uid = u["id"]
        cx, cy = sx(u["hp_per_vp"]), sy(u["best_base_ed_per_tl"])
        col = colors.get(uid, "#38bdf8")
        is_hl = uid == highlight_id
        r = (14 if is_hl else 9.5) if compact else (18 if is_hl else 13)
        if is_hl:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r+9}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="5,4"/>')
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="#07101b" stroke-width="2.5"/>')
        lbl, dx, dy, anchor = short_labels.get(uid, (u["name"], 0, -18, "middle"))
        fs = (16 if is_hl else 13.5) if compact else (20 if is_hl else 16.5)
        parts.append(
            f'<text x="{cx+dx:.1f}" y="{cy+dy:.1f}" fill="{col if is_hl else "#f8fafc"}" '
            f'font-size="{fs}" font-family="{"KanitEB" if is_hl else "KanitB"}" text-anchor="{anchor}">{lbl}</text>'
        )
        parts.append(
            f'<text x="{cx+dx:.1f}" y="{cy+dy+16:.1f}" fill="#94a3b8" '
            f'font-size="{"11" if compact else "13.5"}" font-family="PromptSB" text-anchor="{anchor}">'
            f'({u["hp_per_vp"]:.2f}, {u["best_base_ed_per_tl"]:.2f})</text>'
        )

    return f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" style="display:block; margin:0 auto;">{"".join(parts)}</svg>'


def build_ep07_s06_st01_scatter(report: dict[str, Any]) -> str:
    st01 = [u for u in report["units"] if u["set"] == "ST01"]
    rx = next(u for u in st01 if u["id"] == "ST01-U01")
    svg = st01_scatter_svg(st01, width=730, height=350, highlight_id="ST01-U01", compact=True)
    extra_css = """
    .verdict-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      background: rgba(245, 184, 65, 0.12);
      border: 1.5px solid rgba(245, 184, 65, 0.55);
      border-radius: 12px;
      padding: 10px 16px;
    }
    .vr-left { font-size: 16px; color: #fde68a; line-height: 1.35; }
    .vr-badge {
      font-family: 'KanitEB', sans-serif;
      font-size: 26px;
      color: #07101b;
      background: #f5b841;
      padding: 4px 16px;
      border-radius: 10px;
      white-space: nowrap;
    }
    """
    body = f"""
    <div class="hud-card-9x16">
      <div>
        <div class="eyebrow"><span class="eyebrow-dot"></span>สรุป 6 ตัวในกล่อง ST01 · จำลอง {report['trials']:,} รอบ</div>
        <div class="card-title"><span class="gold">HP คุ้มสุดในกล่อง ({rx['hp_per_vp']:.2f})</span> · ทำไมยัง B-TIER?</div>
      </div>
      {svg}
      <div class="verdict-row">
        <div class="vr-left">HP คุ้มสุด · เล่นง่าย เก่งด่าน Garrison<br/>แต่ <strong>สกิลทั้ง 2 อย่างผูก Garrison หมด</strong> (ด่านตีล้วนเสียเปรียบ)</div>
        <div class="vr-badge">B-TIER</div>
      </div>
      <div class="card-footer">
        <span>ไม่รวม Tactics Cards · จำลอง {report['trials']:,} รอบ</span>
        <span>@tk.tabletop Data Lab</span>
      </div>
    </div>
    """
    return base_page_shell(width=1080, height=1920, body_html=body, extra_css=extra_css, transparent=True)


def build_st01_master_scatter_16x9(report: dict[str, Any], squads: dict[str, Any]) -> str:
    st01 = [u for u in report["units"] if u["set"] == "ST01"]
    svg = st01_scatter_svg(st01, width=980, height=620, highlight_id="ST01-U01", compact=False)
    sorted_u = sorted(st01, key=lambda x: -x["best_base_ed_per_tl"])
    rows_html = []
    for u in sorted_u:
        rows_html.append(f"""
        <tr>
          <td style="font-family:KanitB; color:#f8fafc;">{u['name'].replace(' Gundam', '')}</td>
          <td>{u['vp']}</td>
          <td>{u['hp']}</td>
          <td>{u['start_tl']}</td>
          <td class="cyan">{u['hp_per_vp']:.2f}</td>
          <td class="gold">{u['best_base_ed_per_tl']:.2f}</td>
          <td>{u['best_weapon_ed']:.2f}</td>
          <td>{u['best_weapon_cv']:.2f}</td>
        </tr>
        """)
    top_sq = squads["st01_all_legal_squads"][0]
    extra_css = """
    .top-hdr { display:flex; justify-content:space-between; align-items:flex-end; position:relative; z-index:1; }
    .h1 { font-family:'KanitEB'; font-size:48px; line-height:1.2; margin-top:8px; }
    .badge-lab { background:rgba(56,189,248,0.14); border:1.5px solid rgba(56,189,248,0.5); color:#38bdf8; border-radius:12px; padding:10px 18px; font-family:'KanitB'; font-size:19px; }
    .main-grid { display:grid; grid-template-columns: 1020px 1fr; gap: 36px; position:relative; z-index:1; margin-top:16px; }
    .panel {
      background: rgba(11, 18, 30, 0.88);
      border: 1.5px solid rgba(56, 189, 248, 0.30);
      border-radius: 22px;
      padding: 24px 28px;
    }
    table { width:100%; border-collapse:collapse; margin-top:12px; font-size:18px; }
    th { text-align:center; color:#94a3b8; font-family:'KanitB'; font-size:15px; padding:10px 6px; border-bottom:1.5px solid rgba(148,163,184,0.28); }
    th:first-child, td:first-child { text-align:left; }
    td { text-align:center; padding:13px 6px; border-bottom:1px solid rgba(148,163,184,0.14); color:#e2e8f0; }
    .sq-card {
      margin-top: 26px;
      background: rgba(52, 211, 153, 0.10);
      border: 1.5px solid rgba(52, 211, 153, 0.45);
      border-radius: 16px;
      padding: 18px 20px;
    }
    .ftr { display:flex; justify-content:space-between; color:#94a3b8; font-size:17px; position:relative; z-index:1; }
    """
    body = f"""
    <div class="studio-16x9">
      <div class="grid-overlay"></div>
      <div class="top-hdr">
        <div>
          <div class="eyebrow"><span class="eyebrow-dot"></span>TK TABLETOP · DATA &amp; MATH LAB · ST01 FULL AUDIT</div>
          <div class="h1">ผ่ากล่อง <span class="gold">ST01</span> ด้วย Python Simulation <span class="cyan">{report['trials']:,} รอบ</span></div>
        </div>
        <div class="badge-lab">D10: 4+ Hit · 9–10 Crit (Zero Sys 7+)</div>
      </div>
      <div class="main-grid">
        <div class="panel">{svg}</div>
        <div class="panel">
          <div style="font-family:KanitB; font-size:24px; color:#f8fafc;">ตารางเปรียบเทียบสแตตจริง (Base Kit)</div>
          <table>
            <thead>
              <tr><th>Unit</th><th>VP</th><th>HP</th><th>TL</th><th>HP/VP</th><th>ED/TL</th><th>ED</th><th>CV</th></tr>
            </thead>
            <tbody>{''.join(rows_html)}</tbody>
          </table>
          <div class="sq-card">
            <div style="font-family:KanitB; font-size:16px; color:#34d399; letter-spacing:0.06em;">#1 COMBO ≤ 25 VP (BY SUM BEST ED/TL)</div>
            <div style="font-family:KanitEB; font-size:26px; color:#fff; margin-top:6px;">{' + '.join(top_sq['unit_ids'])}</div>
            <div style="font-size:17px; color:#cbd5e1; margin-top:6px;">
              รวม <strong>{top_sq['total_vp']} VP</strong> · HP รวม <strong>{top_sq['total_hp']}</strong> · Start TL เฉลี่ย <strong>{top_sq['avg_start_tl']:.2f}</strong> · Sum ED/TL <strong class="gold">{top_sq['sum_best_ed_per_tl']:.2f}</strong>
            </div>
          </div>
          <div style="margin-top:18px; font-size:16px; color:#94a3b8; line-height:1.5;">
            * วัดจาก Base Kit ไม่รวม Tactics Cards · Epyon ED/TL สูงสุดในกล่องที่ <strong>Beam Sword (TL 3)</strong> ส่วน RX-78-2 นำด้าน <strong>HP/VP</strong>
          </div>
        </div>
      </div>
      <div class="ftr">
        <span>Source: database/master_database.json (v{report['database_version']}) · Deterministic Seed {report['seed']}</span>
        <span>YouTube: @tk.tabletop</span>
      </div>
    </div>
    """
    return base_page_shell(width=1920, height=1080, body_html=body, extra_css=extra_css, transparent=False)


def build_vidar_comparison_16x9(report: dict[str, Any]) -> str:
    hg = find_scenario(report, "ST01-U06", "Handguns")
    bs = find_scenario(report, "ST01-U06", "Burst Saber (Base 8d")

    xs = list(range(0, 12))
    max_p = max(
        max(hg["dist"].get(str(x), 0.0) for x in xs),
        max(bs["dist"].get(str(x), 0.0) for x in xs),
    ) * 1.15
    sw, sh = 1040, 560
    pl, pr, pt, pb = 72, 32, 32, 76
    pw, ph = sw - pl - pr, sh - pt - pb
    gw = pw / len(xs)
    bars = []
    for f in (0.0, 0.25, 0.5, 0.75, 1.0):
        y = pt + ph * (1 - f)
        bars.append(f'<line x1="{pl}" y1="{y:.1f}" x2="{sw-pr}" y2="{y:.1f}" stroke="rgba(148,163,184,0.16)"/>')
        bars.append(f'<text x="{pl-12}" y="{y+5:.1f}" fill="#94a3b8" font-size="16" font-family="PromptSB" text-anchor="end">{max_p*f*100:.0f}%</text>')
    for i, x in enumerate(xs):
        gx = pl + i * gw
        p1 = hg["dist"].get(str(x), 0.0)
        p2 = bs["dist"].get(str(x), 0.0)
        h1 = (p1 / max_p) * ph
        h2 = (p2 / max_p) * ph
        bw = gw * 0.37
        bars.append(f'<rect x="{gx+5:.1f}" y="{pt+ph-h1:.1f}" width="{bw:.1f}" height="{max(1.5,h1):.1f}" rx="4" fill="#38bdf8"/>')
        bars.append(f'<rect x="{gx+5+bw+4:.1f}" y="{pt+ph-h2:.1f}" width="{bw:.1f}" height="{max(1.5,h2):.1f}" rx="4" fill="#f5b841"/>')
        bars.append(f'<text x="{gx+gw/2:.1f}" y="{sh-40}" fill="#cbd5e1" font-size="17" font-family="KanitB" text-anchor="middle">{x}</text>')
    bars.append(f'<text x="{pl+pw/2:.1f}" y="{sh-10}" fill="#94a3b8" font-size="16" font-family="PromptSB" text-anchor="middle">Total Damage Dealt (ก่อนหัก Shield)</text>')

    extra_css = """
    .top-hdr { display:flex; justify-content:space-between; align-items:flex-end; position:relative; z-index:1; }
    .h1 { font-family:'KanitEB'; font-size:46px; line-height:1.2; margin-top:8px; }
    .grid-2 { display:grid; grid-template-columns: 1090px 1fr; gap: 36px; position:relative; z-index:1; margin-top:20px; }
    .panel {
      background: rgba(11, 18, 30, 0.88);
      border: 1.5px solid rgba(56, 189, 248, 0.30);
      border-radius: 22px;
      padding: 24px 28px;
    }
    .vs-card {
      background: rgba(15, 23, 42, 0.85);
      border-radius: 16px;
      padding: 22px;
      margin-bottom: 18px;
      border-left: 5px solid #38bdf8;
    }
    .vs-card.gold-l { border-left-color: #f5b841; }
    .big-num { font-family:'KanitEB'; font-size:44px; line-height:1.1; }
    .metrics-grid { display:grid; grid-template-columns:1fr 1fr 1fr; gap:12px; margin-top:14px; }
    .mg-item { background:rgba(7,12,22,0.75); border-radius:10px; padding:10px 12px; text-align:center; }
    .mg-lbl { font-size:14px; color:#94a3b8; }
    .mg-val { font-family:'KanitB'; font-size:23px; color:#fff; margin-top:2px; }
    .insight { background:rgba(52,211,153,0.12); border:1.5px solid rgba(52,211,153,0.42); border-radius:14px; padding:16px 20px; font-size:18px; line-height:1.45; color:#d1fae5; }
    .ftr { display:flex; justify-content:space-between; color:#94a3b8; font-size:17px; position:relative; z-index:1; }
    """
    body = f"""
    <div class="studio-16x9">
      <div class="grid-overlay"></div>
      <div class="top-hdr">
        <div>
          <div class="eyebrow"><span class="eyebrow-dot"></span>GUNDAM VIDAR (ST01-U06) · DAMAGE DISTRIBUTION</div>
          <div class="h1"><span class="cyan">Handguns (3d×2 @ TL 3)</span> vs <span class="gold">Burst Saber (8d @ TL 4)</span></div>
        </div>
        <div style="font-size:19px; color:#cbd5e1;">n = {report['trials']:,} Trials</div>
      </div>
      <div class="grid-2">
        <div class="panel">
          <svg width="{sw}" height="{sh}" viewBox="0 0 {sw} {sh}" style="display:block; margin:0 auto;">{''.join(bars)}</svg>
          <div style="display:flex; gap:26px; justify-content:center; margin-top:16px; font-size:18px; color:#e2e8f0;">
            <span><span style="display:inline-block;width:15px;height:15px;background:#38bdf8;border-radius:3px;margin-right:8px;vertical-align:middle;"></span>Handguns (3d + TL0 Repeat 3d)</span>
            <span><span style="display:inline-block;width:15px;height:15px;background:#f5b841;border-radius:3px;margin-right:8px;vertical-align:middle;"></span>Burst Saber (8d, Crit +2)</span>
          </div>
        </div>
        <div class="panel" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <div class="vs-card">
              <div style="font-family:KanitB; font-size:21px; color:#38bdf8;">Handguns · TL 3 · Rng 2</div>
              <div class="big-num cyan">{hg['expected_damage']:.2f} <span style="font-size:20px;color:#cbd5e1;">DMG เฉลี่ย</span></div>
              <div class="metrics-grid">
                <div class="mg-item"><div class="mg-lbl">ED/TL</div><div class="mg-val">{hg['ed_per_tl']:.2f}</div></div>
                <div class="mg-item"><div class="mg-lbl">vs 1-Shield</div><div class="mg-val">{hg['ed_vs_1shield']:.2f}</div></div>
                <div class="mg-item"><div class="mg-lbl">CV</div><div class="mg-val">{hg['cv']:.2f}</div></div>
              </div>
            </div>
            <div class="vs-card gold-l">
              <div style="font-family:KanitB; font-size:21px; color:#f5b841;">Burst Saber · TL 4 · Rng 1</div>
              <div class="big-num gold">{bs['expected_damage']:.2f} <span style="font-size:20px;color:#cbd5e1;">DMG เฉลี่ย</span></div>
              <div class="metrics-grid">
                <div class="mg-item"><div class="mg-lbl">ED/TL</div><div class="mg-val">{bs['ed_per_tl']:.2f}</div></div>
                <div class="mg-item"><div class="mg-lbl">vs 1-Shield</div><div class="mg-val">{bs['ed_vs_1shield']:.2f}</div></div>
                <div class="mg-item"><div class="mg-lbl">CV</div><div class="mg-val">{bs['cv']:.2f}</div></div>
              </div>
            </div>
          </div>
          <div class="insight">
            <strong>Insight:</strong> ถ้านับต่อ 1 TL — <strong>Burst Saber</strong> ยังคุ้มกว่าเล็กน้อย ({bs['ed_per_tl']:.2f} vs {hg['ed_per_tl']:.2f}) และ<strong>แพ้ Shield น้อยกว่า</strong> เพราะ Handguns ตี 2 ครั้งจึงโดนหักโล่ 2 รอบ!
          </div>
        </div>
      </div>
      <div class="ftr">
        <span>Gundam Assemble Rules: D10 4+ Hit, 9–10 Crit · Repeat triggers iff Roll 1 deals ≥ 1 dmg</span>
        <span>YouTube: @tk.tabletop</span>
      </div>
    </div>
    """
    return base_page_shell(width=1920, height=1080, body_html=body, extra_css=extra_css, transparent=False)


def build_avatar_800() -> str:
    extra_css = """
    .wrap {
      width: 800px; height: 800px;
      background:
        radial-gradient(circle at 50% 42%, rgba(56,189,248,0.22), transparent 56%),
        radial-gradient(circle at 50% 75%, rgba(245,184,65,0.16), transparent 52%),
        linear-gradient(160deg, #060b14 0%, #0d1a2e 55%, #070d18 100%);
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
    }
    """
    body = """
    <div class="wrap">
      <svg width="720" height="720" viewBox="0 0 720 720">
        <!-- Subtle outer hex grid ring -->
        <polygon points="360,40 638,200 638,520 360,680 82,520 82,200" fill="none" stroke="rgba(56,189,248,0.38)" stroke-width="5"/>
        <polygon points="360,68 614,214 614,506 360,652 106,506 106,214" fill="rgba(10,20,36,0.88)" stroke="rgba(245,184,65,0.85)" stroke-width="8"/>

        <!-- Rising analytics bars inside hex -->
        <rect x="200" y="452" width="44" height="68" rx="6" fill="rgba(56,189,248,0.30)"/>
        <rect x="262" y="410" width="44" height="110" rx="6" fill="rgba(56,189,248,0.46)"/>
        <rect x="324" y="360" width="44" height="160" rx="6" fill="rgba(56,189,248,0.62)"/>
        <rect x="386" y="318" width="44" height="202" rx="6" fill="rgba(245,184,65,0.72)"/>
        <rect x="448" y="256" width="44" height="264" rx="6" fill="#f5b841"/>

        <!-- Stylized glowing data trend line -->
        <polyline points="196,435 284,380 346,342 408,292 470,224 516,192" fill="none" stroke="#38bdf8" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="516" cy="192" r="11" fill="#38bdf8"/>

        <!-- Stylized D10 facet outline upper-left -->
        <g transform="translate(208,225)">
          <polygon points="0,-58 52,-14 34,46 -34,46 -52,-14" fill="rgba(15,28,48,0.92)" stroke="#f5b841" stroke-width="5"/>
          <polyline points="0,-58 0,46" stroke="rgba(245,184,65,0.55)" stroke-width="3"/>
          <polyline points="-52,-14 0,6 52,-14" stroke="rgba(245,184,65,0.55)" stroke-width="3"/>
          <text x="0" y="18" fill="#ffffff" font-family="KanitEB" font-size="30" text-anchor="middle">D10</text>
        </g>

        <!-- Bold TK monogram -->
        <text x="360" y="428" fill="#ffffff" font-family="KanitEB" font-size="168" text-anchor="middle" letter-spacing="-6"
              stroke="#07101b" stroke-width="14" paint-order="stroke">TK</text>

        <!-- Sub-label -->
        <rect x="218" y="544" width="284" height="46" rx="23" fill="#071220" stroke="#38bdf8" stroke-width="3"/>
        <text x="360" y="576" fill="#38bdf8" font-family="KanitB" font-size="25" text-anchor="middle" letter-spacing="3">DATA LAB</text>
      </svg>
    </div>
    """
    return base_page_shell(width=800, height=800, body_html=body, extra_css=extra_css, transparent=False)


def build_banner_2560x1440() -> str:
    # YouTube mobile/desktop safe center box: 1546 x 423 px centered at (507, 508.5)
    extra_css = """
    .banner {
      position: relative;
      width: 2560px;
      height: 1440px;
      background:
        radial-gradient(circle at 22% 50%, rgba(56,189,248,0.18), transparent 42%),
        radial-gradient(circle at 78% 48%, rgba(245,184,65,0.16), transparent 40%),
        linear-gradient(135deg, #050911 0%, #0b1628 50%, #060b14 100%);
      overflow: hidden;
    }
    .hex-bg {
      position: absolute;
      inset: 0;
      opacity: 0.28;
    }
    .safe-center {
      position: absolute;
      left: 507px;
      top: 508px;
      width: 1546px;
      height: 423px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 58px;
    }
    .brand-left { display: flex; align-items: center; gap: 32px; }
    .brand-kicker {
      font-family: 'KanitB', sans-serif;
      font-size: 22px;
      letter-spacing: 0.14em;
      color: #38bdf8;
      text-transform: uppercase;
      line-height: 1.3;
    }
    .brand-title {
      font-family: 'KanitEB', sans-serif;
      font-size: 66px;
      line-height: 1.15;
      color: #ffffff;
      letter-spacing: -0.01em;
      white-space: nowrap;
    }
    .brand-sub {
      font-family: 'PromptSB', sans-serif;
      font-size: 27px;
      line-height: 1.4;
      color: #e2e8f0;
      margin-top: 8px;
      white-space: nowrap;
    }
    .pill-row { display: flex; gap: 12px; margin-top: 18px; }
    .pill {
      padding: 6px 18px;
      border-radius: 999px;
      font-family: 'KanitB', sans-serif;
      font-size: 20px;
      background: rgba(15, 23, 42, 0.85);
      border: 1.5px solid rgba(56, 189, 248, 0.45);
      color: #bae6fd;
    }
    .pill.gold-p { border-color: rgba(245, 184, 65, 0.65); color: #fde68a; }
    """
    body = """
    <div class="banner">
      <svg class="hex-bg" width="2560" height="1440" viewBox="0 0 2560 1440">
        <defs>
          <pattern id="hex" width="120" height="104" patternUnits="userSpaceOnUse">
            <polygon points="60,2 118,30 118,74 60,102 2,74 2,30" fill="none" stroke="rgba(56,189,248,0.28)" stroke-width="1.5"/>
          </pattern>
        </defs>
        <rect width="2560" height="1440" fill="url(#hex)"/>
        <line x1="0" y1="508" x2="2560" y2="508" stroke="rgba(56,189,248,0.35)" stroke-width="2"/>
        <line x1="0" y1="931" x2="2560" y2="931" stroke="rgba(245,184,65,0.35)" stroke-width="2"/>
      </svg>
      <div class="safe-center">
        <div class="brand-left">
          <!-- Compact Icon Mark -->
          <svg width="210" height="210" viewBox="0 0 210 210">
            <polygon points="105,10 189,58 189,152 105,200 21,152 21,58" fill="#091526" stroke="#f5b841" stroke-width="6"/>
            <rect x="52" y="128" width="18" height="32" rx="3" fill="rgba(56,189,248,0.45)"/>
            <rect x="78" y="106" width="18" height="54" rx="3" fill="rgba(56,189,248,0.72)"/>
            <rect x="104" y="84" width="18" height="76" rx="3" fill="#38bdf8"/>
            <rect x="130" y="60" width="18" height="100" rx="3" fill="#f5b841"/>
            <polyline points="54,116 87,94 113,74 140,46" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>
            <circle cx="140" cy="46" r="6" fill="#38bdf8"/>
          </svg>
          <div>
            <div class="brand-kicker">GUNDAM ASSEMBLE &amp; TABLETOP WARGAMES</div>
            <div class="brand-title">TK TABLETOP <span class="gold">| DATA LAB</span></div>
            <div class="brand-sub">วิเคราะห์เมต้าด้วยสถิติ ความน่าจะเป็น D10 และ Simulation จริง</div>
            <div class="pill-row">
              <span class="pill gold-p">Monte Carlo n=100,000</span>
              <span class="pill">ED / TL Math</span>
              <span class="pill">25 VP Meta Lab</span>
            </div>
          </div>
        </div>
        <!-- Mini distribution graphic on right inside safe zone -->
        <svg width="240" height="200" viewBox="0 0 240 200">
          <rect x="0" y="0" width="240" height="200" rx="18" fill="rgba(10,18,32,0.82)" stroke="rgba(56,189,248,0.4)" stroke-width="2"/>
          <text x="120" y="34" fill="#38bdf8" font-family="KanitB" font-size="16" text-anchor="middle">D10 DAMAGE CURVE</text>
          <rect x="26" y="136" width="20" height="36" rx="3" fill="rgba(148,163,184,0.45)"/>
          <rect x="54" y="112" width="20" height="60" rx="3" fill="rgba(56,189,248,0.55)"/>
          <rect x="82" y="84" width="20" height="88" rx="3" fill="#38bdf8"/>
          <rect x="110" y="64" width="20" height="108" rx="3" fill="#38bdf8"/>
          <rect x="138" y="78" width="20" height="94" rx="3" fill="#f5b841"/>
          <rect x="166" y="102" width="20" height="70" rx="3" fill="#f5b841"/>
          <rect x="194" y="130" width="20" height="42" rx="3" fill="#f5b841"/>
          <line x1="132" y1="48" x2="132" y2="176" stroke="#ff6b63" stroke-width="2.5" stroke-dasharray="5,4"/>
        </svg>
      </div>
    </div>
    """
    return base_page_shell(width=2560, height=1440, body_html=body, extra_css=extra_css, transparent=False)


def build_ep07_s02_range3_diagram() -> str:
    # Clean tactical hex-grid Range 3 radius diagram around RX-78-2 showing Vidar & Epyon (+2 dice each = 11 dice)
    hex_size = 33.0
    cx0, cy0 = 365.0, 178.0

    def hex_to_xy(q: int, r: int) -> tuple[float, float]:
        # Pointy-top axial hex coordinates
        x = cx0 + hex_size * (1.7320508 * q + 0.8660254 * r)
        y = cy0 + hex_size * (1.5 * r)
        return x, y

    import math
    def hex_pts(x: float, y: float, s: float) -> str:
        return " ".join(
            f"{x + s * math.cos(math.radians(60 * i - 30)):.1f},{y + s * math.sin(math.radians(60 * i - 30)):.1f}"
            for i in range(6)
        )

    def hex_dist(q: int, r: int) -> int:
        return (abs(q) + abs(q + r) + abs(r)) // 2

    # Key units on axial grid (show dist=2 and dist=3 edge clearly with zero overlap!)
    rx_pos = (0, 0)
    vidar_pos = (3, -1)   # dist = 3 (outermost edge of Range 3!)
    epyon_pos = (-2, 1)   # dist = 2 (inside Range 3!)

    cells = []
    for q in range(-3, 4):
        for r in range(-3, 4):
            d = hex_dist(q, r)
            if d > 3:
                continue
            x, y = hex_to_xy(q, r)
            if (q, r) == rx_pos:
                fill, stroke, sw = "#2c2210", "#f5b841", 3.2
            elif (q, r) in (vidar_pos, epyon_pos):
                fill, stroke, sw = "#0c283d", "#38bdf8", 3.0
            elif d == 3:
                fill, stroke, sw = "rgba(56, 189, 248, 0.10)", "rgba(56, 189, 248, 0.58)", 1.6
            else:
                fill, stroke, sw = "rgba(56, 189, 248, 0.05)", "rgba(148, 163, 184, 0.28)", 1.2
            cells.append(f'<polygon points="{hex_pts(x, y, hex_size - 2)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    rx_x, rx_y = hex_to_xy(*rx_pos)
    vi_x, vi_y = hex_to_xy(*vidar_pos)
    ep_x, ep_y = hex_to_xy(*epyon_pos)

    lines_and_badges = f"""
      <!-- Link lines placed UNDER the hex unit circles so text stays 100% crisp -->
      <line x1="{rx_x:.1f}" y1="{rx_y:.1f}" x2="{vi_x:.1f}" y2="{vi_y:.1f}" stroke="#38bdf8" stroke-width="3" stroke-dasharray="6,5"/>
      <line x1="{rx_x:.1f}" y1="{rx_y:.1f}" x2="{ep_x:.1f}" y2="{ep_y:.1f}" stroke="#38bdf8" stroke-width="3" stroke-dasharray="6,5"/>

      <!-- Re-draw solid unit hex caps on top of dashed lines -->
      <polygon points="{hex_pts(rx_x, rx_y, hex_size - 2)}" fill="#2c2210" stroke="#f5b841" stroke-width="3.2"/>
      <polygon points="{hex_pts(vi_x, vi_y, hex_size - 2)}" fill="#0c283d" stroke="#38bdf8" stroke-width="3.0"/>
      <polygon points="{hex_pts(ep_x, ep_y, hex_size - 2)}" fill="#0c283d" stroke="#38bdf8" stroke-width="3.0"/>

      <!-- Distance badges on midpoints (with generous spacing from unit hexes) -->
      <rect x="{(rx_x+vi_x)/2 - 36:.1f}" y="{(rx_y+vi_y)/2 - 13:.1f}" width="72" height="24" rx="12" fill="#071220" stroke="#38bdf8" stroke-width="1.8"/>
      <text x="{(rx_x+vi_x)/2:.1f}" y="{(rx_y+vi_y)/2 + 4:.1f}" fill="#7dd3fc" font-family="KanitEB" font-size="13" text-anchor="middle">ระยะ 3</text>

      <rect x="{(rx_x+ep_x)/2 - 34:.1f}" y="{(rx_y+ep_y)/2 - 13:.1f}" width="68" height="24" rx="12" fill="#071220" stroke="#38bdf8" stroke-width="1.8"/>
      <text x="{(rx_x+ep_x)/2:.1f}" y="{(rx_y+ep_y)/2 + 4:.1f}" fill="#7dd3fc" font-family="KanitEB" font-size="13" text-anchor="middle">ระยะ 2</text>

      <!-- Unit labels cleanly centered inside solid unit hex caps -->
      <text x="{rx_x:.1f}" y="{rx_y - 4:.1f}" fill="#ffffff" font-family="KanitEB" font-size="12.5" text-anchor="middle">RX-78-2</text>
      <text x="{rx_x:.1f}" y="{rx_y + 13:.1f}" fill="#fde68a" font-family="KanitB" font-size="11.5" text-anchor="middle">ฐาน 7 เต๋า</text>

      <text x="{vi_x:.1f}" y="{vi_y - 4:.1f}" fill="#ffffff" font-family="KanitEB" font-size="13" text-anchor="middle">เพื่อน 1</text>
      <text x="{vi_x:.1f}" y="{vi_y + 13:.1f}" fill="#7dd3fc" font-family="KanitEB" font-size="12" text-anchor="middle">+2 เต๋า</text>

      <text x="{ep_x:.1f}" y="{ep_y - 4:.1f}" fill="#ffffff" font-family="KanitEB" font-size="13" text-anchor="middle">เพื่อน 2</text>
      <text x="{ep_x:.1f}" y="{ep_y + 13:.1f}" fill="#7dd3fc" font-family="KanitEB" font-size="12" text-anchor="middle">+2 เต๋า</text>

      <!-- Range 3 rim label cleanly above hex cluster -->
      <rect x="267" y="4" width="196" height="26" rx="13" fill="#071220" stroke="#38bdf8" stroke-width="1.6"/>
      <text x="365" y="22" fill="#bae6fd" font-family="KanitB" font-size="13.5" text-anchor="middle">ขอบเขตระยะ 3 ช่อง (Range 3)</text>
    """

    extra_css = """
    .eq-strip {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 12px;
      background: rgba(15, 23, 42, 0.90);
      border: 1.5px solid rgba(245, 184, 65, 0.55);
      border-radius: 14px;
      padding: 11px 16px;
      font-family: 'KanitEB', sans-serif;
      font-size: 23px;
      color: #f8fafc;
    }
    .eq-chip { padding: 3px 12px; border-radius: 9px; background: rgba(56,189,248,0.18); color: #7dd3fc; font-size: 19px; }
    .eq-chip.gold-c { background: rgba(245,184,65,0.22); color: #fde68a; }
    .eq-chip.total-c { background: #f5b841; color: #07101b; font-size: 22px; padding: 4px 14px; }
    """
    body = f"""
    <div class="hud-card-9x16">
      <div>
        <div class="eyebrow"><span class="eyebrow-dot"></span>ST01-T01 EPIC SHOT · ระยะเพื่อนที่บวกเต๋า</div>
        <div class="card-title">ยืนใน <span class="cyan">ระยะ 3 ช่อง</span> ได้ <span class="gold">+2 เต๋า</span> ต่อตัว!</div>
      </div>
      <svg width="730" height="348" viewBox="0 0 730 348" style="display:block; margin: 0 auto;">
        {''.join(cells)}
        {lines_and_badges}
      </svg>
      <div class="eq-strip">
        <span class="eq-chip gold-c">ฐาน 7 เต๋า</span>
        <span>+</span>
        <span class="eq-chip">เพื่อน 1 (+2)</span>
        <span>+</span>
        <span class="eq-chip">เพื่อน 2 (+2)</span>
        <span>=</span>
        <span class="eq-chip total-c">11 เต๋า!</span>
      </div>
      <div class="card-footer">
        <span>ระยะยิง Epic Shot: Range 5 | ยืนไกลเกิน 3 ช่อง = ไม่ได้โบนัส!</span>
        <span>@tk.tabletop Data Lab</span>
      </div>
    </div>
    """
    return base_page_shell(width=1080, height=1920, body_html=body, extra_css=extra_css, transparent=True)


def build_ep07_s03_epic_shot_allies(report: dict[str, Any]) -> str:
    s0 = find_scenario(report, "ST01-U01", "Epic Shot (0 Allies = 7d)")
    s1 = find_scenario(report, "ST01-U01", "Epic Shot (1 Ally = 9d)")
    s2 = find_scenario(report, "ST01-U01", "Epic Shot (2 Allies = 11d)")

    rows = [
        ("อยู่คนเดียว (0 เพื่อน · 7 เต๋า)", "สูงสุดแค่ 9 ดาเมจ — ไม่มีทางดับ!", s0, "#94a3b8", "rgba(148,163,184,0.18)"),
        ("มีเพื่อน 1 ตัวใกล้ๆ (9 เต๋า)", "สูงสุดแค่ 11 ดาเมจ — ขาดอีก 1!", s1, "#38bdf8", "rgba(56,189,248,0.18)"),
        ("มีเพื่อนครบ 2 ตัว (11 เต๋า)", "ต้องทอยเข้า ≥10 จาก 11 ลูก + ติดคริ (+2) = 12+ ดาเมจ", s2, "#f5b841", "rgba(245,184,65,0.22)"),
    ]
    max_pct = 20.0  # Scale cleanly so ~11% fills clearly vs 0%
    rows_html = []
    for title, sub, sc, color, glow in rows:
        p12 = sc["p_kill_12hp"] * 100.0
        fill_w = max(2.0 if p12 == 0 else 6.0, min(100.0, p12 / max_pct * 100.0))
        rows_html.append(f"""
        <div class="lad-row">
          <div class="lad-meta">
            <div>
              <div class="lad-name">{title}</div>
              <div class="lad-sub">{sub}</div>
            </div>
            <div class="pct-pill" style="border-color:{color}; color:{color};">
              {p12:.1f}%
            </div>
          </div>
          <div class="bar-track">
            <div class="bar-fill" style="width:{fill_w:.1f}%; background:{color}; box-shadow:0 0 16px {glow};"></div>
          </div>
        </div>
        """)

    extra_css = """
    .lad-list { display: flex; flex-direction: column; gap: 22px; margin: 8px 0 6px; }
    .lad-meta { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; gap: 12px; }
    .lad-name { font-family: 'KanitB', sans-serif; font-size: 22px; color: #f8fafc; line-height: 1.28; }
    .lad-sub { font-size: 15.5px; color: #cbd5e1; line-height: 1.35; margin-top: 2px; }
    .pct-pill {
      font-family: 'KanitEB', sans-serif;
      font-size: 32px;
      line-height: 1.1;
      background: rgba(15, 23, 42, 0.94);
      border: 2px solid #94a3b8;
      border-radius: 14px;
      padding: 6px 16px;
      min-width: 126px;
      text-align: center;
      flex-shrink: 0;
    }
    .bar-track {
      height: 28px;
      width: 100%;
      background: rgba(30, 41, 59, 0.72);
      border-radius: 10px;
      overflow: hidden;
      border: 1px solid rgba(148, 163, 184, 0.16);
    }
    .bar-fill { height: 100%; border-radius: 9px; }
    .rule-bar {
      background: rgba(255, 107, 99, 0.13);
      border: 1.5px solid rgba(255, 107, 99, 0.48);
      border-radius: 12px;
      padding: 12px 16px;
      font-size: 17px;
      line-height: 1.4;
      color: #fecaca;
      text-align: center;
    }
    """
    body = f"""
    <div class="hud-card-9x16">
      <div>
        <div class="eyebrow"><span class="eyebrow-dot"></span>ST01-T01 EPIC SHOT · กรณีไม่มี UPGRADE หรือดีบัฟ (เป้า HP 12)</div>
        <div class="card-title" style="font-size:29px;">โอกาส One-Shot <span class="coral">Char's Zaku II</span> กี่ %?</div>
      </div>
      <div class="lad-list">
        {''.join(rows_html)}
      </div>
      <div class="rule-bar" style="background:rgba(245,184,65,0.12); border-color:rgba(245,184,65,0.52); color:#fde68a;">
        11 เต๋าต้องเข้า <strong style="color:#fff">≥10 จาก 11 ลูก + ติดคริ (+2)</strong> → โอกาสแค่ <strong style="color:#fff">11.0%!</strong>
      </div>
      <div class="card-footer">
        <span>จำลอง {report['trials']:,} รอบ | D10: ออก 4+ เข้า · 9–10 คริ +2</span>
        <span>@tk.tabletop Data Lab</span>
      </div>
    </div>
    """
    return base_page_shell(width=1080, height=1920, body_html=body, extra_css=extra_css, transparent=True)


def build_ep07_s04_upgrade_vs_fracture(report: dict[str, Any]) -> str:
    u1 = find_scenario(report, "ST01-U01", "Epic Shot (2 Allies + 1 Str Upgrade = 12d)")
    u2 = find_scenario(report, "ST01-U01", "Epic Shot (2 Allies + 2 Str Upgrades = 13d)")
    f9 = find_scenario(report, "ST01-U01", "Epic Shot (1 Ally = 9d) + Fracture (+3)")
    f11 = find_scenario(report, "ST01-U01", "Epic Shot (2 Allies = 11d) + Fracture (+3)")

    items = [
        ("11 เต๋า + 1 Str Upgrade (12 เต๋า)", "เฉลี่ย 10.3 ดาเมจ", u1["p_kill_12hp"] * 100, "#38bdf8"),
        ("11 เต๋า + 2 Str Upgrades (13 เต๋า)", "เฉลี่ย 11.0 ดาเมจ", u2["p_kill_12hp"] * 100, "#60a5fa"),
        ("9 เต๋า (เพื่อน 1 ตัว) + Fracture (+3)", "ชนะสะสม 2 Str Upgrade!", f9["p_kill_12hp"] * 100, "#fb923c"),
        ("11 เต๋า (เพื่อน 2 ตัว) + Fracture (+3)", f"เจอ Shield 1 ใบยัง {f11['p_kill_12hp_vs_1shield']*100:.1f}%!", f11["p_kill_12hp"] * 100, "#f5b841"),
    ]
    rows_html = []
    for title, sub, pct, color in items:
        rows_html.append(f"""
        <div class="uf-row">
          <div class="uf-meta">
            <div>
              <div class="uf-name">{title}</div>
              <div class="uf-sub">{sub}</div>
            </div>
            <div class="uf-val" style="color:{color};">{pct:.1f}%</div>
          </div>
          <div class="uf-track">
            <div class="uf-fill" style="width:{min(100.0, pct):.1f}%; background:{color};"></div>
          </div>
        </div>
        """)

    extra_css = """
    .uf-list { display: flex; flex-direction: column; gap: 15px; margin: 8px 0 4px; }
    .uf-meta { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 6px; gap: 10px; }
    .uf-name { font-family: 'KanitB', sans-serif; font-size: 19.5px; color: #f8fafc; line-height: 1.25; }
    .uf-sub { font-size: 14px; color: #cbd5e1; line-height: 1.25; }
    .uf-val { font-family: 'KanitEB', sans-serif; font-size: 28px; line-height: 1.1; flex-shrink: 0; }
    .uf-track {
      height: 24px;
      width: 100%;
      background: rgba(30, 41, 59, 0.75);
      border-radius: 8px;
      overflow: hidden;
      border: 1px solid rgba(148, 163, 184, 0.16);
    }
    .uf-fill { height: 100%; border-radius: 7px; }
    .uf-tip {
      background: rgba(245, 184, 65, 0.13);
      border: 1.5px solid rgba(245, 184, 65, 0.55);
      border-radius: 12px;
      padding: 11px 16px;
      font-size: 17px;
      line-height: 1.38;
      color: #fde68a;
      text-align: center;
    }
    """
    body = f"""
    <div class="hud-card-9x16">
      <div>
        <div class="eyebrow"><span class="eyebrow-dot"></span>วิธีดันโอกาส ONE-SHOT · UPGRADE VS DEBUFF</div>
        <div class="card-title">ใส่ <span class="cyan">Upgrade</span> vs แปะ <span class="gold">Fracture</span> อันไหนโหดกว่า?</div>
      </div>
      <div class="uf-list">
        {''.join(rows_html)}
      </div>
      <div class="uf-tip">
        แปะ <strong style="color:#fff">Fracture (+3 ดาเมจ)</strong> คุ้มกว่าสะสม Strength Upgrade 2 ชิ้น!
      </div>
      <div class="card-footer">
        <span>เป้า: HP 12 (เช่น Char) | Fracture หลังหัก Shield · n = {report['trials']:,}</span>
        <span>@tk.tabletop Data Lab</span>
      </div>
    </div>
    """
    return base_page_shell(width=1080, height=1920, body_html=body, extra_css=extra_css, transparent=True)


def build_ep07_s06_verdict_summary(report: dict[str, Any]) -> str:
    s11 = find_scenario(report, "ST01-U01", "Epic Shot (2 Allies = 11d)")
    s11f = find_scenario(report, "ST01-U01", "Epic Shot (2 Allies = 11d) + Fracture (+3)")
    extra_css = """
    .v-kpis { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 8px 0 4px; }
    .v-card {
      background: rgba(15, 23, 42, 0.88);
      border: 1.5px solid rgba(148, 163, 184, 0.30);
      border-radius: 16px;
      padding: 16px 18px;
      text-align: center;
    }
    .v-card.gold-v { border-color: rgba(245, 184, 65, 0.65); background: rgba(245, 184, 65, 0.12); }
    .v-lbl { font-family: 'KanitB', sans-serif; font-size: 17px; color: #e2e8f0; }
    .v-num { font-family: 'KanitEB', sans-serif; font-size: 54px; line-height: 1.12; margin: 4px 0; }
    .v-sub { font-size: 14.5px; color: #cbd5e1; line-height: 1.3; }
    .real-box {
      background: rgba(15, 23, 42, 0.82);
      border: 1px solid rgba(56, 189, 248, 0.35);
      border-radius: 14px;
      padding: 14px 20px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      font-size: 18px;
      color: #e2e8f0;
      line-height: 1.38;
    }
    .v-stamp {
      background: linear-gradient(90deg, rgba(245, 184, 65, 0.22), rgba(245, 184, 65, 0.10));
      border: 2px solid #f5b841;
      border-radius: 14px;
      padding: 12px 18px;
      text-align: center;
      font-family: 'KanitEB', sans-serif;
      font-size: 27px;
      color: #fde68a;
    }
    """
    body = f"""
    <div class="hud-card-9x16">
      <div>
        <div class="eyebrow"><span class="eyebrow-dot"></span>สรุปผลจำลอง {report['trials']:,} รอบ · EPIC SHOT VS CHAR (HP 12)</div>
        <div class="card-title">One-Shot <span class="gold">เป็นไปได้จริง</span>… แต่เกิดยาก!</div>
      </div>
      <div class="v-kpis">
        <div class="v-card">
          <div class="v-lbl">11 เต๋า (ไม่มีดีบัฟ)</div>
          <div class="v-num cyan">{s11['p_kill_12hp']*100:.1f}%</div>
          <div class="v-sub">เฉลี่ย {s11['expected_damage']:.1f} ดาเมจ · โอกาสราว 1 ใน 10</div>
        </div>
        <div class="v-card gold-v">
          <div class="v-lbl">11 เต๋า + Fracture (+3)</div>
          <div class="v-num gold">{s11f['p_kill_12hp']*100:.1f}%</div>
          <div class="v-sub">เจอ Shield 1 ใบยัง {s11f['p_kill_12hp_vs_1shield']*100:.1f}%!</div>
        </div>
      </div>
      <div class="real-box">
        <div>• ต้องพาเพื่อน <strong style="color:#7dd3fc">2 ตัว</strong> มายืนใกล้ๆ ใน <strong style="color:#7dd3fc">ระยะ 3 ช่อง</strong></div>
        <div>• ต้องให้เพื่อนช่วยแปะ <strong style="color:#fde68a">Fracture</strong> ก่อน + <strong style="color:#fca5a5">เสี่ยงยืนกระจุกโดน AOE!</strong></div>
      </div>
      <div class="v-stamp">ทำได้จริง · แต่โอกาสเกิดในเกมจริงค่อนข้างยาก!</div>
      <div class="card-footer">
        <span>เป้า: Char's Zaku II (HP 12) | จำลอง {report['trials']:,} รอบ</span>
        <span>@tk.tabletop Data Lab</span>
      </div>
    </div>
    """
    return base_page_shell(width=1080, height=1920, body_html=body, extra_css=extra_css, transparent=True)


def main() -> None:
    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    squads = json.loads(SQUADS_PATH.read_text(encoding="utf-8"))
    browser = find_browser()

    jobs = [
        ("ep07-s02-range3-diagram-9x16.png", CHARTS_DIR, build_ep07_s02_range3_diagram(), 1080, 1920, True),
        ("ep07-s03-epic-shot-allies-9x16.png", CHARTS_DIR, build_ep07_s03_epic_shot_allies(report), 1080, 1920, True),
        ("ep07-s04-upgrade-vs-fracture-9x16.png", CHARTS_DIR, build_ep07_s04_upgrade_vs_fracture(report), 1080, 1920, True),
        ("ep07-s05-verdict-summary-9x16.png", CHARTS_DIR, build_ep07_s06_verdict_summary(report), 1080, 1920, True),
        ("ep07-s06-st01-scatter-9x16.png", CHARTS_DIR, build_ep07_s06_st01_scatter(report), 1080, 1920, True),
        ("st01-master-scatter-16x9.png", CHARTS_DIR, build_st01_master_scatter_16x9(report, squads), 1920, 1080, False),
        ("st01-vidar-handguns-vs-saber-16x9.png", CHARTS_DIR, build_vidar_comparison_16x9(report), 1920, 1080, False),
        ("tk-tabletop-avatar.png", BRAND_DIR, build_avatar_800(), 800, 800, False),
        ("tk-tabletop-banner.png", BRAND_DIR, build_banner_2560x1440(), 2560, 1440, False),
    ]
    for filename, target_dir, html, w, h, transp in jobs:
        render_html_to_png(browser, html, target_dir / filename, w, h, transp)


if __name__ == "__main__":
    main()
