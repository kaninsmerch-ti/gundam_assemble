"""
Generate 23 transparent RGBA 1080x1920 borderless phrase-synced spoken subtitle PNG overlays for EP 02 V2.

Follows `overlay-safe-zones-and-design.md`:
- Band 1 (Upper Hook / Title): Y: 292-460 px, X: 85-875 px (borderless Kanit ExtraBold + Prompt SemiBold)
- Band 2 (Hero Stage): Y: 470-1080 px (100% clear except S04 3-card spotlight)
- Band 3 (Borderless Spoken Subtitles): Y: 1125-1310 px, X: 85-875 px (Prompt SemiBold 42px, no pill box)
- Zero raw color emojis.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "canva" / "Gundam Assemble" / "EP02" / "overlays_v2_sub"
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
  color: #ffffff;
  -webkit-font-smoothing: antialiased;
}}
.canvas {{
  position: relative;
  width: 1080px;
  height: 1920px;
  background: transparent;
}}

/* Band 1: Y 292..460 px, X 85..875 px (790px wide) */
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

/* Band 2: S04 Card Spotlight inside Y 470..1080 px, X 85..875 px */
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

/* Band 3: Borderless Spoken Subtitles Y 1125..1310 px, X 85..875 px */
.band3-sub {{
  position: absolute;
  top: 1125px;
  left: 85px;
  width: 790px;
  height: 185px;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
}}
.sub-line {{
  font-family: 'PromptCustom', sans-serif;
  font-weight: 600;
  font-size: 42px;
  line-height: 1.24;
  color: #ffffff;
  -webkit-text-stroke: 3.5px rgba(0, 0, 0, 0.88);
  paint-order: stroke fill;
  text-shadow: 0 5px 18px rgba(0, 0, 0, 0.95), 0 2px 6px rgba(0, 0, 0, 1.0);
}}
"""


SCENES: list[dict[str, object]] = [
    # S01
    {
        "filename": "ep02-v2-sub-s01-01.png",
        "title": '<span class="hl-gold">หยุดเอา</span> Char\'s Zaku II<br>ไปชนตรงๆ!',
        "sub": "Gundam Assemble · ST01-U04",
        "line": 'ถ้าเอา <span class="hl-gold">Char\'s Zaku II</span><br>ใน Gundam Assemble วิ่งชนกลางวง',
    },
    {
        "filename": "ep02-v2-sub-s01-02.png",
        "title": '<span class="hl-gold">หยุดเอา</span> Char\'s Zaku II<br>ไปชนตรงๆ!',
        "sub": "Gundam Assemble · ST01-U04",
        "line": 'แล้วแตกตั้งแต่<span class="hl-gold">เทิร์นแรก</span>',
    },
    {
        "filename": "ep02-v2-sub-s01-03.png",
        "title": '<span class="hl-gold">หยุดเอา</span> Char\'s Zaku II<br>ไปชนตรงๆ!',
        "sub": "Gundam Assemble · ST01-U04",
        "line": 'คุณกำลังเล่นตัว <span class="hl-gold">7 VP</span><br>ที่เก่งสุด',
    },
    {
        "filename": "ep02-v2-sub-s01-04.png",
        "title": '<span class="hl-gold">หยุดเอา</span> Char\'s Zaku II<br>ไปชนตรงๆ!',
        "sub": "Gundam Assemble · ST01-U04",
        "line": 'ในกล่อง ST01 <span class="hl-gold">ผิดวิธีอยู่!</span>',
    },
    # S02
    {
        "filename": "ep02-v2-sub-s02-01.png",
        "title": 'หน้าที่จริง:<br><span class="hl-gold">ลบอัปเกรด</span>แล้วชิ่ง!',
        "sub": "เก็บ 1 Energy กด Checkmate ก่อนยิง",
        "line": 'ตัวนี้เลือดแค่ <span class="hl-gold">12</span><br>ไม่ใช่ตัวแทงค์ครับ',
    },
    {
        "filename": "ep02-v2-sub-s02-02.png",
        "title": 'หน้าที่จริง:<br><span class="hl-gold">ลบอัปเกรด</span>แล้วชิ่ง!',
        "sub": "เก็บ 1 Energy กด Checkmate ก่อนยิง",
        "line": 'หน้าที่จริงคืออ้อมข้าง<br>เก็บ <span class="hl-gold">1 Energy</span> กด Checkmate',
    },
    {
        "filename": "ep02-v2-sub-s02-03.png",
        "title": 'หน้าที่จริง:<br><span class="hl-gold">ลบอัปเกรด</span>แล้วชิ่ง!',
        "sub": "เก็บ 1 Energy กด Checkmate ก่อนยิง",
        "line": 'ได้<span class="hl-gold">แม่น +2</span> แถมลบอัปเกรดศัตรู<br>ก่อนจะชิ่งหนี!',
    },
    # S03
    {
        "filename": "ep02-v2-sub-s03-01.png",
        "title": 'คอมโบ 1 เทิร์น:<br>ยิง + แดช + <span class="hl-gold">เตะฟรี!</span>',
        "sub": "Three-Times Faster: แดชไกลขึ้น +1 ช่อง",
        "line": 'เปิด <span class="hl-gold">Checkmate</span> ยิง Bazooka 7 เต๋า<br>ติดคริแรงขึ้น +2',
    },
    {
        "filename": "ep02-v2-sub-s03-02.png",
        "title": 'คอมโบ 1 เทิร์น:<br>ยิง + แดช + <span class="hl-gold">เตะฟรี!</span>',
        "sub": "Three-Times Faster: แดชไกลขึ้น +1 ช่อง",
        "line": 'พอยิงเข้าได้ <span class="hl-gold">ฟรี Dash</span><br>ที่ Timeline 0',
    },
    {
        "filename": "ep02-v2-sub-s03-03.png",
        "title": 'คอมโบ 1 เทิร์น:<br>ยิง + แดช + <span class="hl-gold">เตะฟรี!</span>',
        "sub": "Three-Times Faster: แดชไกลขึ้น +1 ช่อง",
        "line": 'แถมแดชไกลขึ้น<br>อีก <span class="hl-gold">+1 ช่อง</span>',
    },
    {
        "filename": "ep02-v2-sub-s03-04.png",
        "title": 'คอมโบ 1 เทิร์น:<br>ยิง + แดช + <span class="hl-gold">เตะฟรี!</span>',
        "sub": "Three-Times Faster: แดชไกลขึ้น +1 ช่อง",
        "line": 'พุ่งเข้าประชิดแล้วแถม<br><span class="hl-gold">Char Kick ฟรี +1 ดาเมจ!</span>',
    },
    # S04
    {
        "filename": "ep02-v2-sub-s04-01.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "line": 'อยากป่วนหนักขึ้นในกล่องแรก<br>หยิบ <span class="hl-gold">3 ใบนี้เลย!</span>',
        "cards": {"left": "T08", "hero": "T10", "right": "T07"},
    },
    {
        "filename": "ep02-v2-sub-s04-02.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "line": '<span class="hl-gold">Crimson Execution</span>: ฟรี Dash<br>ฟัน Heat Hawk แปะ Fracture TL 0',
        "cards": {"left": "T08", "hero": "T10", "right": "T07"},
    },
    {
        "filename": "ep02-v2-sub-s04-03.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "line": 'เตะ <span class="hl-gold">Char Kick เบิ้ล</span><br>ได้อีกรอบ!',
        "cards": {"left": "T08", "hero": "T10", "right": "T07"},
    },
    {
        "filename": "ep02-v2-sub-s04-04.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "line": 'เสริมด้วย <span class="hl-gold">Breaking Blow</span><br>บวก 2 เต๋าลบอัปเกรด',
        "cards": {"left": "T10", "hero": "T08", "right": "T07"},
    },
    {
        "filename": "ep02-v2-sub-s04-05.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "line": 'กับ <span class="hl-gold">Thrust Boosters</span><br>เติมสปีดครับ',
        "cards": {"left": "T10", "hero": "T07", "right": "T08"},
    },
    # S05
    {
        "filename": "ep02-v2-sub-s05-01.png",
        "title": 'ทีม 22 VP:<br>แซ็คเปิด <span class="hl-gold">วิดาร์ปิด!</span>',
        "sub": "จัดครบ 3 ตัวใน ST01 (ชาร์ 7 · วิดาร์ 7 · 78 8)",
        "line": 'จัดทีม <span class="hl-gold">22 VP</span><br>จบในกล่อง ST01',
    },
    {
        "filename": "ep02-v2-sub-s05-02.png",
        "title": 'ทีม 22 VP:<br>แซ็คเปิด <span class="hl-gold">วิดาร์ปิด!</span>',
        "sub": "จัดครบ 3 ตัวใน ST01 (ชาร์ 7 · วิดาร์ 7 · 78 8)",
        "line": 'ให้ <span class="hl-gold">Char\'s Zaku II</span> วิ่งลบอัปเกรด<br>แล้วแปะ Fracture เปิดทาง',
    },
    {
        "filename": "ep02-v2-sub-s05-03.png",
        "title": 'ทีม 22 VP:<br>แซ็คเปิด <span class="hl-gold">วิดาร์ปิด!</span>',
        "sub": "จัดครบ 3 ตัวใน ST01 (ชาร์ 7 · วิดาร์ 7 · 78 8)",
        "line": 'ให้ <span class="hl-gold">Gundam Vidar</span> พุ่งฟันปิดเกม<br>และ RX-78-2 ยืนคุมจุด',
    },
    {
        "filename": "ep02-v2-sub-s05-04.png",
        "title": 'ทีม 22 VP:<br>แซ็คเปิด <span class="hl-gold">วิดาร์ปิด!</span>',
        "sub": "จัดครบ 3 ตัวใน ST01 (ชาร์ 7 · วิดาร์ 7 · 78 8)",
        "line": 'ถ้ามีกล่องเสริม <span class="hl-gold">DX01</span><br>จับคู่ Zeong ยิ่งโหด!',
    },
    # S06
    {
        "filename": "ep02-v2-sub-s06-01.png",
        "title": 'เล่นเป็น = <span class="hl-gold">S-TIER</span><br>คุ้มสุดใน 7 VP!',
        "sub": "ตัวป่วนอันดับ 1 ของกล่อง ST01",
        "line": 'สรุปเลย: เลือด <span class="hl-gold">12</span> ไม่ใช่จุดอ่อน<br>ถ้าเล่นแบบลบอัปเกรดแล้วชิ่ง',
    },
    {
        "filename": "ep02-v2-sub-s06-02.png",
        "title": 'เล่นเป็น = <span class="hl-gold">S-TIER</span><br>คุ้มสุดใน 7 VP!',
        "sub": "ตัวป่วนอันดับ 1 ของกล่อง ST01",
        "line": 'ตัวนี้คือระดับ <span class="hl-gold">S-TIER</span><br>ที่คุ้มที่สุดใน 7 VP!',
    },
    {
        "filename": "ep02-v2-sub-s06-03.png",
        "title": 'เล่นเป็น = <span class="hl-gold">S-TIER</span><br>คุ้มสุดใน 7 VP!',
        "sub": "ตัวป่วนอันดับ 1 ของกล่อง ST01",
        "line": '<span class="hl-gold">เซฟคลิปนี้</span>ไว้เปิดดู<br>ก่อนลงสนาม ST01 ตาหน้า',
    },
    {
        "filename": "ep02-v2-sub-s06-04.png",
        "title": 'เล่นเป็น = <span class="hl-gold">S-TIER</span><br>คุ้มสุดใน 7 VP!',
        "sub": "ตัวป่วนอันดับ 1 ของกล่อง ST01",
        "line": 'จะได้ไม่เอาแซ็คชาร์<br>ไป<span class="hl-gold">แตกฟรี</span>อีกครับ!',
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
    {cards_html}
    <div class="band3-sub">
      <div class="sub-line">{scene['line']}</div>
    </div>
  </div>
</body>
</html>
"""
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_ep02_v2_sub_"))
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
