"""
Generate 8 transparent RGBA 1080x1920 safe-zone editorial PNG overlays for EP 02 V2.

Follows `overlay-safe-zones-and-design.md`:
- Band 1 (Upper Hook / Title): Y: 290-465 px, X: 85-875 px (borderless Kanit ExtraBold + Prompt SemiBold)
- Band 2 (Hero Stage): Y: 470-1080 px (100% clear except S04 3-card spotlight)
- Band 3 (Lower-Mid Callout Pill): Y: 1098-1322 px, X: 85-875 px (790x224 sleek dark pill)
- Zero raw color emojis, zero muddy scrims, zero nested dashboard boxes.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "canva" / "Gundam Assemble" / "EP02" / "overlays_v2"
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
  color: #f8fafc;
  -webkit-font-smoothing: antialiased;
}}
.canvas {{
  position: relative;
  width: 1080px;
  height: 1920px;
  background: transparent;
}}

/* Band 1: Y 290..465 px, X 85..875 px (790px wide) */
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

/* Band 3: Y 1098..1322 px, X 85..875 px (790x224 px) */
.band3-pill {{
  position: absolute;
  top: 1098px;
  left: 85px;
  width: 790px;
  height: 224px;
  background: rgba(10, 12, 16, 0.84);
  border: 1.8px solid #c89a38;
  border-radius: 20px;
  padding: 22px 26px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.55);
}}
.callout-tag {{
  font-family: 'PromptCustom', sans-serif;
  font-weight: 600;
  font-size: 28px;
  line-height: 1.15;
  color: #f5b841;
  letter-spacing: 0.8px;
  margin-bottom: 10px;
  white-space: nowrap;
}}
.callout-copy {{
  font-family: 'PromptCustom', sans-serif;
  font-weight: 600;
  font-size: 36px;
  line-height: 1.22;
  color: #f8fafc;
}}
"""


SCENES: list[dict[str, object]] = [
    {
        "filename": "ep02-v2-overlay-s01.png",
        "title": '<span class="hl-gold">หยุดเอา</span> Char\'s Zaku II<br>ไปชนตรงๆ!',
        "sub": "Gundam Assemble · ST01-U04",
        "tag": "MISTAKE #1",
        "copy": "HP แค่ 12 บางสุดในกล่อง!<br>เล่นถูก = ตัวป่วน S-Tier ใน 7 VP",
    },
    {
        "filename": "ep02-v2-overlay-s02.png",
        "title": 'หน้าที่จริง:<br><span class="hl-gold">ลบอัปเกรด</span>แล้วชิ่ง!',
        "sub": "เก็บ 1 Energy กด Checkmate ก่อนยิง",
        "tag": "PRO RULE",
        "copy": "1E → Checkmate: แม่น +2 ลบอัปเกรด<br>อ้อมข้างแล้วชิ่ง ห้ามแลกกลางวง!",
    },
    {
        "filename": "ep02-v2-overlay-s03.png",
        "title": 'คอมโบ 1 เทิร์น:<br>ยิง + แดช + <span class="hl-gold">เตะฟรี!</span>',
        "sub": "Three-Times Faster: แดชไกลขึ้น +1 ช่อง",
        "tag": "4-STEP COMBO",
        "copy": "Checkmate → Bazooka 7 เต๋า (Crit +2)<br>ฟรี Dash TL 0 → Char Kick +1 Dmg",
    },
    {
        "filename": "ep02-v2-overlay-s04-a.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "tag": "SIGNATURE · ST01-T10",
        "copy": "Crimson Execution: ฟรี Dash + ฟัน TL 0<br>แปะ Fracture → เตะ Char Kick เบิ้ล!",
        "cards": {"left": "T08", "hero": "T10", "right": "T07"},
    },
    {
        "filename": "ep02-v2-overlay-s04-b.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "tag": "NEUTRAL · ST01-T08",
        "copy": "Breaking Blow: +2 เต๋า ลบอัปเกรด<br>ป่วนตัวหลักฝั่งตรงข้ามในกล่องแรก",
        "cards": {"left": "T10", "hero": "T08", "right": "T07"},
    },
    {
        "filename": "ep02-v2-overlay-s04-c.png",
        "title": '3 การ์ด ST01<br>ที่ทำให้<span class="hl-gold">เตะเบิ้ล!</span>',
        "sub": "การ์ดจริงในกล่องแรก ไม่ต้องซื้อเสริม",
        "tag": "NEUTRAL · ST01-T07",
        "copy": "Thrust Boosters: เติม Speed Upgrade<br>เปิดทางอ้อมข้างให้เข้าถึงไวขึ้น",
        "cards": {"left": "T10", "hero": "T07", "right": "T08"},
    },
    {
        "filename": "ep02-v2-overlay-s05.png",
        "title": 'ทีม 22 VP:<br>แซ็คเปิด <span class="hl-gold">วิดาร์ปิด!</span>',
        "sub": "จัดครบ 3 ตัวใน ST01 (ชาร์ 7 · วิดาร์ 7 · 78 8)",
        "tag": "ST01 KILL TEAM · 22 VP",
        "copy": "Zaku II แปะ Fracture → Vidar ปิดเกม<br>RX-78-2 คุมจุด (+DX01 Zeong)",
    },
    {
        "filename": "ep02-v2-overlay-s06.png",
        "title": 'เล่นเป็น = <span class="hl-gold">S-TIER</span><br>คุ้มสุดใน 7 VP!',
        "sub": "ตัวป่วนอันดับ 1 ของกล่อง ST01",
        "tag": "SAVE FOR GAME NIGHT",
        "copy": "เซฟไว้ดูก่อนลงสนาม ST01 ตาหน้า!<br>(สูตรการ์ดอยู่ในคอมเมนต์ปักหมุด)",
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
    <div class="band3-pill">
      <div class="callout-tag">{scene['tag']}</div>
      <div class="callout-copy">{scene['copy']}</div>
    </div>
  </div>
</body>
</html>
"""
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_ep02_v2_ov_"))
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
