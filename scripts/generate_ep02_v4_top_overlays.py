"""
Generate 8 transparent RGBA 1080x1920 Band 1 + S04-Card PNG overlays (no Band 3) for EP 02 V4.
Band 3 spoken subtitles are rendered dynamically at 30fps via FFmpeg `libass` (.ass).
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "canva" / "Gundam Assemble" / "EP02" / "overlays_v4_top"
FONT_KANIT = (ROOT_DIR / "assets" / "fonts" / "Kanit-ExtraBold.ttf").resolve().as_uri()
FONT_PROMPT = (ROOT_DIR / "assets" / "fonts" / "Prompt-SemiBold.ttf").resolve().as_uri()

CARDS = {
    "T10": (ROOT_DIR / "assets" / "card-references" / "ST01" / "ST01-T10-crimson-execution.png").resolve().as_uri(),
    "T08": (ROOT_DIR / "assets" / "card-references" / "ST01" / "ST01-T08-breaking-blow.png").resolve().as_uri(),
    "T07": (ROOT_DIR / "assets" / "card-references" / "ST01" / "ST01-T07-thrust-boosters.png").resolve().as_uri(),
}

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path("/usr/bin/google-chrome"),
    Path("/usr/bin/chromium"),
    Path("/usr/bin/chromium-browser"),
]


def find_browser() -> Path:
    for p in EDGE_CANDIDATES:
        if p.exists():
            return p
    which = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("msedge")
    if which:
        return Path(which)
    raise FileNotFoundError("Microsoft Edge or Chrome not found.")


BASE_CSS = f"""
@font-face {{
  font-family: 'KanitCustom';
  src: url('{FONT_KANIT}') format('truetype');
  font-weight: 800;
  font-style: normal;
}}
@font-face {{
  font-family: 'PromptCustom';
  src: url('{FONT_PROMPT}') format('truetype');
  font-weight: 600;
  font-style: normal;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1080px;
  height: 1920px;
  background: transparent !important;
  overflow: hidden;
  color: #f8fafc;
  -webkit-font-smoothing: antialiased;
}}
.canvas {{
  position: relative;
  width: 1080px;
  height: 1920px;
  background: transparent;
}}
.band1 {{
  position: absolute;
  top: 292px;
  left: 85px;
  width: 790px;
  text-align: center;
}}
.hook-title {{
  font-family: 'KanitCustom', sans-serif;
  font-weight: 800;
  font-size: 58px;
  line-height: 1.05;
  color: #ffffff;
  -webkit-text-stroke: 3px rgba(0, 0, 0, 0.78);
  paint-order: stroke fill;
  text-shadow: 0 5px 18px rgba(0, 0, 0, 0.92), 0 2px 6px rgba(0, 0, 0, 0.98);
}}
.hl-gold {{ color: #f5b841; }}
.hook-sub {{
  margin-top: 6px;
  font-family: 'PromptCustom', sans-serif;
  font-weight: 600;
  font-size: 32px;
  line-height: 1.18;
  color: #f1f5f9;
  white-space: nowrap;
  -webkit-text-stroke: 2px rgba(0, 0, 0, 0.75);
  paint-order: stroke fill;
  text-shadow: 0 3px 12px rgba(0, 0, 0, 0.92);
}}
.card-stage {{
  position: absolute;
  top: 0;
  left: 0;
  width: 1080px;
  height: 1920px;
}}
.card-tuck {{
  position: absolute;
  top: 625px;
  height: 360px;
  width: auto;
  border-radius: 14px;
  opacity: 0.44;
  filter: brightness(0.75);
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.65);
  z-index: 1;
}}
.card-tuck.left {{
  left: 255px;
  transform: translateX(-50%) rotate(-8deg);
}}
.card-tuck.right {{
  left: 705px;
  transform: translateX(-50%) rotate(8deg);
}}
.card-hero {{
  position: absolute;
  top: 565px;
  left: 480px;
  height: 495px;
  width: auto;
  transform: translateX(-50%);
  border-radius: 16px;
  border: 2px solid rgba(245, 184, 65, 0.85);
  box-shadow: 0 18px 42px rgba(0, 0, 0, 0.72);
  z-index: 2;
}}
"""


SCENES: list[dict[str, object]] = [
    {
        "filename": "ep02-v4-top-s01.png",
        "title": 'HP แค่ 12 ทำไมถึงเป็น<br><span class="hl-gold">S-TIER?!</span>',
        "sub": "Gundam Assemble · ST01-U04 Char's Zaku II",
        "band1_top": 235,
    },
    {
        "filename": "ep02-v4-top-s02.png",
        "title": 'สแตต + 2 อาวุธ:<br>ป่วนไวแถม<span class="hl-gold">ยิง 7 เต๋า!</span>',
        "sub": "7 VP · HP 12 · Start TL 2 สายป่วนประหยัดแต้ม",
        "band1_top": 250,
    },
    {
        "filename": "ep02-v4-top-s03.png",
        "title": '3 Ability เด็ด →<br>สูตรคอมโบ<span class="hl-gold">เตะฟรี!</span>',
        "sub": "1. Checkmate · 2. Three-Times Faster · 3. Char Kick",
        "band1_top": 130,
        "title_size": 52,
        "sub_size": 25,
    },
    {
        "filename": "ep02-v4-top-s04-a.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "band1_top": 292,
        "cards": {"left": "T08", "hero": "T10", "right": "T07"},
    },
    {
        "filename": "ep02-v4-top-s04-b.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "band1_top": 292,
        "cards": {"left": "T10", "hero": "T08", "right": "T07"},
    },
    {
        "filename": "ep02-v4-top-s04-c.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "band1_top": 292,
        "cards": {"left": "T10", "hero": "T07", "right": "T08"},
    },
    {
        "filename": "ep02-v4-top-s05.png",
        "title": 'ทีม 22 VP:<br>แซ็คเปิด <span class="hl-gold">วิดาร์ปิด!</span>',
        "sub": "จัดครบ 3 ตัวใน ST01 (ชาร์ 7 · วิดาร์ 7 · 78 8)",
        "band1_top": 255,
    },
    {
        "filename": "ep02-v4-top-s06.png",
        "title": 'สรุป: <span class="hl-gold">S-TIER</span><br>คุ้มสุดใน 7 VP!',
        "sub": "HP 12 ไม่ใช่จุดอ่อน ถ้าเล่นถูกจังหวะ",
        "band1_top": 292,
    },
]


def render_overlay(browser: Path, scene: dict[str, object], out_path: Path) -> None:
    cards_html = ""
    if "cards" in scene:
        c = scene["cards"]  # type: ignore[index]
        cards_html = (
            '<div class="card-stage">'
            f'<img class="card-tuck left" src="{CARDS[c["left"]]}" />'
            f'<img class="card-tuck right" src="{CARDS[c["right"]]}" />'
            f'<img class="card-hero" src="{CARDS[c["hero"]]}" />'
            "</div>"
        )

    band1_top = int(scene.get("band1_top", 292))  # type: ignore[arg-type]
    title_size = int(scene.get("title_size", 58))  # type: ignore[arg-type]
    sub_size = int(scene.get("sub_size", 32))  # type: ignore[arg-type]

    html_str = f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8" />
<style>{BASE_CSS}</style>
</head>
<body>
  <div class="canvas">
    <div class="band1" style="top: {band1_top}px;">
      <div class="hook-title" style="font-size: {title_size}px;">{scene['title']}</div>
      <div class="hook-sub" style="font-size: {sub_size}px;">{scene['sub']}</div>
    </div>
    {cards_html}
  </div>
</body>
</html>
"""
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_ep02_v4_top_"))
    try:
        html_file = tmp_dir / "overlay.html"
        profile_dir = tmp_dir / "profile"
        html_file.write_text(html_str, encoding="utf-8")
        cmd = [
            str(browser),
            "--headless",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={profile_dir}",
            "--window-size=1080,1920",
            "--default-background-color=00000000",
            "--allow-file-access-from-files",
            f"--screenshot={out_path.resolve()}",
            html_file.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if res.returncode != 0 or not out_path.exists():
            raise RuntimeError(f"Edge render failed for {out_path.name}: {res.stderr}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main() -> None:
    browser = find_browser()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for sc in SCENES:
        out_path = OUT_DIR / str(sc["filename"])
        render_overlay(browser, sc, out_path)
        print(f"Rendered {out_path.name} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
