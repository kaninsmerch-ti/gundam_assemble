"""
Generate 6 transparent RGBA 1080x1920 Band 1 PNG overlays (no Band 3) for EP 01 V2.
Band 3 spoken subtitles are rendered dynamically at 30fps via FFmpeg `libass` (.ass).
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "canva" / "Gundam Assemble" / "EP01" / "overlays_v2_top"
FONT_KANIT = (ROOT_DIR / "assets" / "fonts" / "Kanit-ExtraBold.ttf").resolve().as_uri()
FONT_PROMPT = (ROOT_DIR / "assets" / "fonts" / "Prompt-SemiBold.ttf").resolve().as_uri()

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
  top: 290px;
  left: 85px;
  width: 790px;
  padding: 6px 14px;
  background: radial-gradient(ellipse at 50% 50%, rgba(8, 10, 16, 0.48) 0%, rgba(8, 10, 16, 0.18) 60%, transparent 82%);
  text-align: center;
}}
.hook-title {{
  font-family: 'KanitCustom', sans-serif;
  font-weight: 800;
  font-size: 54px;
  line-height: 1.02;
  color: #ffffff;
  -webkit-text-stroke: 3.5px rgba(0, 0, 0, 0.85);
  paint-order: stroke fill;
  text-shadow: 0 5px 18px rgba(0, 0, 0, 0.95), 0 2px 6px rgba(0, 0, 0, 0.98);
}}
.hl-gold {{ color: #f5b841; }}
.hook-sub {{
  margin-top: 4px;
  font-family: 'PromptCustom', sans-serif;
  font-weight: 600;
  font-size: 29px;
  line-height: 1.15;
  color: #f1f5f9;
  white-space: nowrap;
  -webkit-text-stroke: 2.2px rgba(0, 0, 0, 0.82);
  paint-order: stroke fill;
  text-shadow: 0 3px 12px rgba(0, 0, 0, 0.95);
}}
"""


SCENES: list[dict[str, str]] = [
    {
        "filename": "ep01-v2-top-s01.png",
        "title": 'สายต่อกันพลา<br><span class="hl-gold">เคยเป็นปะ?</span>',
        "sub": "ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ",
    },
    {
        "filename": "ep01-v2-top-s02.png",
        "title": 'จนลองเปิดใจให้<br><span class="hl-gold">Gundam Assemble</span>',
        "sub": "บอร์ดเกมกันพลาจิ๋วจาก Bandai · กล่อง ST01",
    },
    {
        "filename": "ep01-v2-top-s03.png",
        "title": 'บอกกันตรงๆ<br><span class="hl-gold">ตอนแรกก็ลังเล</span>',
        "sub": "หุ่นจิ๋ว ~5 ซม. · ฉากกระดาษ · พลาสติกเทา",
    },
    {
        "filename": "ep01-v2-top-s04.png",
        "title": 'แต่พอลองไปเล่น…<br><span class="hl-gold">มันส์กว่าที่คิด!</span>',
        "sub": "เหมือน Warhammer ย่อส่วน · ไม่ต้องวัดตลับเมตร",
    },
    {
        "filename": "ep01-v2-top-s05.png",
        "title": '<span class="hl-gold">งบพันต้นๆ</span> ได้ครบ 6 หุ่น<br>เล่นได้ 2 คน!',
        "sub": "Starter Set 01 (ST01) · ครบพร้อมเล่น",
    },
    {
        "filename": "ep01-v2-top-s06.png",
        "title": 'สายต่อหุ่น<br><span class="hl-gold">เริ่มอันนี้ง่ายสุดละ!</span>',
        "sub": "อยากรู้เรื่องไหน เมนต์ถามไว้ได้เลย",
    },
]


def render_overlay(browser: Path, scene: dict[str, str], out_path: Path) -> None:
    html_str = f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8" />
<style>{BASE_CSS}</style>
</head>
<body>
  <div class="canvas">
    <div class="band1">
      <div class="hook-title">{scene['title']}</div>
      <div class="hook-sub">{scene['sub']}</div>
    </div>
  </div>
</body>
</html>
"""
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_ep01_v2_top_"))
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
        out_path = OUT_DIR / sc["filename"]
        render_overlay(browser, sc, out_path)
        print(f"Rendered {out_path.name} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
