"""
Generate 8 transparent RGBA 1080x1920 Band 1 + S04-Card PNG overlays (no Band 3) for EP 04.
Band 3 spoken subtitles are rendered dynamically at 30fps via FFmpeg `libass` (.ass).
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "canva" / "Gundam Assemble" / "EP04" / "overlays_top"
FONT_KANIT = (ROOT_DIR / "assets" / "fonts" / "Kanit-ExtraBold.ttf").resolve().as_uri()
FONT_PROMPT = (ROOT_DIR / "assets" / "fonts" / "Prompt-SemiBold.ttf").resolve().as_uri()

CARDS = {
    "T03": (ROOT_DIR / "assets" / "card-references" / "ST01" / "ST01-T03-iron-blooded-tenacity.png").resolve().as_uri(),
    "T16": (ROOT_DIR / "assets" / "card-references" / "ST01" / "ST01-T16-limiter-release.png").resolve().as_uri(),
    "T09": (ROOT_DIR / "assets" / "card-references" / "ST01" / "ST01-T09-quick-block.png").resolve().as_uri(),
}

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
  font-size: 30px;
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
        "filename": "ep04-top-s01.png",
        "title": 'อย่าเพิ่งเล่น Barbatos<br>ถ้ายังไม่รู้<span class="hl-gold">ทริคตีตัวเอง!</span>',
        "sub": "Gundam Assemble · ST01-U03 Barbatos Lupus Rex",
        "band1_top": 235,
        "title_size": 52,
        "sub_size": 27,
    },
    {
        "filename": "ep04-top-s02.png",
        "title": 'สแตต + 2 อาวุธ:<br>ถึกสุดแถม<span class="hl-gold">ดึงเข้าฟัน!</span>',
        "sub": "10 VP · HP 17 ถึกสุดใน ST01 · Start TL 2",
        "band1_top": 175,
        "title_size": 54,
        "sub_size": 28,
    },
    {
        "filename": "ep04-top-s03.png",
        "title": '3 Ability + <span class="hl-gold">คอมโบสายคลั่ง</span><br>(กับข้อควรระวัง!)',
        "sub": "1. Annihilate · 2. Exertion · 3. Fight to the End",
        "band1_top": 155,
        "title_size": 50,
        "sub_size": 25,
    },
    {
        "filename": "ep04-top-s04-a.png",
        "title": '3 การ์ด ST01<br><span class="hl-gold">เลือด 1 ไม่ตาย</span> + ฟัน 12 เต๋า!',
        "sub": "การ์ดจริงในกล่องแรก เล่นคอมโบได้ทันที",
        "band1_top": 280,
        "title_size": 52,
        "sub_size": 28,
        "cards": {"left": "T16", "hero": "T03", "right": "T09"},
    },
    {
        "filename": "ep04-top-s04-b.png",
        "title": '3 การ์ด ST01<br><span class="hl-gold">เลือด 1 ไม่ตาย</span> + ฟัน 12 เต๋า!',
        "sub": "การ์ดจริงในกล่องแรก เล่นคอมโบได้ทันที",
        "band1_top": 280,
        "title_size": 52,
        "sub_size": 28,
        "cards": {"left": "T03", "hero": "T16", "right": "T09"},
    },
    {
        "filename": "ep04-top-s04-c.png",
        "title": '3 การ์ด ST01<br><span class="hl-gold">เลือด 1 ไม่ตาย</span> + ฟัน 12 เต๋า!',
        "sub": "การ์ดจริงในกล่องแรก เล่นคอมโบได้ทันที",
        "band1_top": 280,
        "title_size": 52,
        "sub_size": 28,
        "cards": {"left": "T03", "hero": "T09", "right": "T16"},
    },
    {
        "filename": "ep04-top-s05.png",
        "title": 'ทีม 24 VP:<br><span class="hl-gold">คู่หู IBO</span> + แซ็คชาร์!',
        "sub": "จัดจบใน ST01 (บาร์บาทอส 10 · วิดาร์ 7 · ชาร์ 7)",
        "band1_top": 235,
        "title_size": 56,
        "sub_size": 27,
    },
    {
        "filename": "ep04-top-s06.png",
        "title": 'สรุป: <span class="hl-gold">A-TIER</span><br>สายแลกเลือดที่มันส์สุด!',
        "sub": "ถึก 17 HP · ดึงฟันสะใจ · เลือด 1 พลิกเกม",
        "band1_top": 285,
        "title_size": 56,
        "sub_size": 29,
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
    sub_size = int(scene.get("sub_size", 30))  # type: ignore[arg-type]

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
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_ep04_top_"))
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
