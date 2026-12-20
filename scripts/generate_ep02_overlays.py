"""
Generate 6 transparent RGBA 1080x1920 HUD overlays for EP 02 (ST01-U04 Char's Zaku II).
Leaves center miniature band (y = 330..1080px) completely clear, avoids bottom 25%
(y >= 1440px) and right 15% (x >= 918px) TikTok/Reels UI zones.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "canva" / "Gundam Assemble" / "EP02" / "overlays"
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


BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px;
  height: 1920px;
  background: transparent !important;
  overflow: hidden;
  font-family: 'Bahnschrift', 'Leelawadee UI', 'Segoe UI', 'Tahoma', sans-serif;
  color: #f8fafc;
}
.canvas {
  position: relative;
  width: 1080px;
  height: 1920px;
  background: transparent;
}
.top-scrim {
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 360px;
  background: linear-gradient(180deg, rgba(10, 12, 16, 0.78) 0%, rgba(10, 12, 16, 0.45) 68%, rgba(10, 12, 16, 0) 100%);
}
.bot-scrim {
  position: absolute;
  top: 1060px; left: 0; right: 0; bottom: 0;
  background: linear-gradient(0deg, rgba(10, 12, 16, 0.72) 0%, rgba(10, 12, 16, 0.42) 55%, rgba(10, 12, 16, 0) 100%);
}
.top-hud {
  position: absolute;
  top: 72px;
  left: 44px;
  width: 874px;
}
.eyebrow-row {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}
.eyebrow-pill {
  background: linear-gradient(135deg, #e53935 0%, #991b1b 100%);
  border: 1.5px solid rgba(245, 184, 65, 0.75);
  border-radius: 999px;
  padding: 6px 18px;
  font-size: 21px;
  font-weight: 800;
  letter-spacing: 1.2px;
  color: #ffffff;
  text-transform: uppercase;
  box-shadow: 0 6px 20px rgba(229, 57, 53, 0.35);
}
.step-pill {
  background: rgba(20, 23, 29, 0.88);
  border: 1.5px solid rgba(245, 184, 65, 0.6);
  border-radius: 999px;
  padding: 6px 16px;
  font-size: 20px;
  font-weight: 700;
  color: #f5b841;
  letter-spacing: 0.8px;
}
.headline {
  font-size: 48px;
  font-weight: 800;
  line-height: 1.22;
  color: #ffffff;
  text-shadow: 0 4px 18px rgba(0, 0, 0, 0.88), 0 1px 4px rgba(0, 0, 0, 0.95);
}
.hl-gold { color: #f5b841; }
.hl-red { color: #ff6b63; }
.hl-green { color: #2ee6a6; }
.sub-top {
  margin-top: 8px;
  font-size: 26px;
  font-weight: 600;
  color: #e2e8f0;
  text-shadow: 0 3px 12px rgba(0, 0, 0, 0.9);
}

.lower-card {
  position: absolute;
  top: 1225px;
  left: 44px;
  width: 870px;
  background: linear-gradient(155deg, rgba(20, 23, 29, 0.90) 0%, rgba(12, 14, 18, 0.94) 100%);
  border: 2px solid rgba(245, 184, 65, 0.52);
  border-left: 7px solid #e53935;
  border-radius: 18px;
  padding: 14px 20px;
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.62);
}
.lower-card.tall {
  top: 1190px;
}
.stat-row {
  display: flex;
  gap: 10px;
  margin-bottom: 10px;
}
.stat-box {
  flex: 1;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.14);
  border-radius: 10px;
  padding: 6px 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.stat-lbl {
  font-size: 18px;
  font-weight: 700;
  color: #cbd5e1;
  letter-spacing: 0.6px;
}
.stat-val {
  font-size: 25px;
  font-weight: 800;
  color: #f5b841;
}
.list-row {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 10px;
  padding: 8px 12px;
  margin-top: 7px;
  font-size: 22px;
  font-weight: 600;
  line-height: 1.28;
}
.list-row:first-child { margin-top: 0; }
.badge-tag {
  flex-shrink: 0;
  padding: 3px 11px;
  border-radius: 8px;
  font-size: 20px;
  font-weight: 800;
  letter-spacing: 0.4px;
}
.tag-red { background: rgba(229, 57, 53, 0.25); color: #ff8a80; border: 1px solid rgba(229, 57, 53, 0.55); }
.tag-gold { background: rgba(245, 184, 65, 0.22); color: #f5b841; border: 1px solid rgba(245, 184, 65, 0.55); }
.tag-green { background: rgba(46, 230, 166, 0.18); color: #2ee6a6; border: 1px solid rgba(46, 230, 166, 0.50); }
.tag-blue { background: rgba(56, 217, 245, 0.18); color: #38d9f5; border: 1px solid rgba(56, 217, 245, 0.45); }

.verdict-wrap {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 12px;
}
.verdict-stamp {
  background: linear-gradient(135deg, #f5b841 0%, #e53935 100%);
  color: #0b0d11;
  font-size: 38px;
  font-weight: 900;
  padding: 10px 26px;
  border-radius: 14px;
  letter-spacing: 1.5px;
  box-shadow: 0 8px 26px rgba(245, 184, 65, 0.35);
}
.verdict-note {
  font-size: 30px;
  font-weight: 800;
  color: #ffffff;
}
"""

SCENES = [
    {
        "id": "ep02-overlay-s01.png",
        "step": "01 / 06 · HOOK",
        "headline": "Char's Zaku II <span class='hl-gold'>เก่งจริง</span> หรือแค่<span class='hl-red'>ตัวบาง?!</span>",
        "sub_top": "Gundam Assemble · ST01-U04 Unit Review",
        "card_html": """
          <div class="stat-row">
            <div class="stat-box"><span class="stat-lbl">HP</span><span class="stat-val">12</span></div>
            <div class="stat-box"><span class="stat-lbl">VP COST</span><span class="stat-val">7</span></div>
            <div class="stat-box"><span class="stat-lbl">START TL</span><span class="stat-val">2</span></div>
          </div>
          <div class="list-row">
            <span class="badge-tag tag-gold">45 วิ</span>
            <span>สรุป Ability ทีเด็ด · ข้อดี-ข้อควรระวัง · การ์ด &amp; สูตรจัดทีม ST01!</span>
          </div>
        """,
    },
    {
        "id": "ep02-overlay-s02.png",
    "tall": True,
        "step": "02 / 06 · COMBO",
        "headline": "🔥 <span class='hl-gold'>THE CHAR KICK</span> คอมโบป่วน!",
        "sub_top": "เร็วกว่าชาวบ้าน 3 เท่า (Dash +1 ช่อง)",
        "card_html": """
          <div class="stat-row">
            <div class="stat-box"><span class="stat-lbl">HP</span><span class="stat-val">12</span></div>
            <div class="stat-box"><span class="stat-lbl">VP</span><span class="stat-val">7</span></div>
            <div class="stat-box"><span class="stat-lbl">START TL</span><span class="stat-val">2</span></div>
          </div>
          <div class="list-row"><span class="badge-tag tag-gold">1. CHECKMATE</span><span>1E: แม่น +2 · ลบอัปเกรดศัตรู 1 ชิ้น</span></div>
          <div class="list-row"><span class="badge-tag tag-red">2. BAZOOKA</span><span>TL 4 · Rng 4 · Str 7 (7 เต๋า + ฟรี Dash TL 0)</span></div>
          <div class="list-row"><span class="badge-tag tag-gold">3. CHAR KICK</span><span>พุ่งชิดศัตรู → แถมฟรีอีก +1 Damage!</span></div>
        """,
    },
    {
        "id": "ep02-overlay-s03.png",
        "step": "03 / 06 · PROS / CONS",
        "headline": "<span class='hl-green'>ข้อดี</span> vs <span class='hl-red'>ข้อควรระวัง</span> ตรงๆ",
        "sub_top": "ST01-U04 · คุ้มแค่ไหนในเด็ค 3 ตัว?",
        "card_html": """
          <div class="list-row" style="border-left: 4px solid #2ee6a6;">
            <span class="badge-tag tag-green">🟢 ข้อดี</span>
            <span>คุ้มแค่ <b>7 VP</b> · Dash ไกล +1 ช่อง · ลบอัปเกรด &amp; แปะ <b>Fracture</b></span>
          </div>
          <div class="list-row" style="border-left: 4px solid #ff5252;">
            <span class="badge-tag tag-red">🔴 ระวัง</span>
            <span><b>HP 12 บางมาก</b> ห้ามพุ่งเดี่ยวกลางวง · Checkmate ใช้ <b>1 Energy</b></span>
          </div>
        """,
    },
    {
        "id": "ep02-overlay-s04.png",
        "step": "04 / 06 · CARDS",
        "headline": "🃏 <span class='hl-gold'>Tactics Cards</span> คู่ใจ (ใน ST01)",
        "sub_top": "จบครบในกล่องเริ่มต้น ไม่ต้องเปิดกล่องเสริม",
        "card_html": """
          <div class="list-row"><span class="badge-tag tag-red">ST01-T10</span><span><b>Crimson Execution:</b> ฟรี Dash + ฟัน Heat Hawk ที่ TL 0!</span></div>
          <div class="list-row"><span class="badge-tag tag-gold">ST01-T08</span><span><b>Breaking Blow:</b> Str +2 &amp; ทำลายอัปเกรดศัตรู</span></div>
          <div class="list-row"><span class="badge-tag tag-gold">ST01-T07</span><span><b>Thrust Boosters:</b> เพิ่ม +1 Speed Upgrade ให้ทีม</span></div>
        """,
    },
    {
        "id": "ep02-overlay-s05.png",
    "tall": True,
        "step": "05 / 06 · TEAM COMP",
        "headline": "🤝 สูตรจัดทีม <span class='hl-gold'>3 ตัว</span> จบใน ST01",
        "sub_top": "22 VP สมดุลครบ: เปิดเกม + ปิดเกม + ยึดจุด",
        "card_html": """
          <div class="stat-row">
            <div class="stat-box"><span class="stat-lbl">ZAKU II</span><span class="stat-val" style="font-size:24px;">7 VP</span></div>
            <div class="stat-box"><span class="stat-lbl">VIDAR</span><span class="stat-val" style="font-size:24px;">7 VP</span></div>
            <div class="stat-box"><span class="stat-lbl">RX-78-2</span><span class="stat-val" style="font-size:24px;">8 VP</span></div>
          </div>
          <div class="list-row"><span class="badge-tag tag-red">ST01 ทีม</span><span>ชาร์วิ่งเปิดแปะ Fracture → วิดาร์ฟัน 8 เต๋าปิดเกม!</span></div>
          <div class="list-row"><span class="badge-tag tag-blue">อัปเกรด</span><span>+DX01 Zeong (Char Kick 2 Dmg!) / +EX02 Aerial</span></div>
        """,
    },
    {
        "id": "ep02-overlay-s06.png",
        "step": "06 / 06 · VERDICT",
        "headline": "🏆 คำตัดสิน: <span class='hl-gold'>S-TIER</span> กล่องแรก!",
        "sub_top": "ST01-U04 Char's Zaku II · Fast Encounter",
        "card_html": """
          <div class="verdict-wrap">
            <div class="verdict-stamp">S-TIER</div>
            <div class="verdict-note">ต้องมีติดแทบทุกเด็ค!</div>
          </div>
          <div class="list-row">
            <span class="badge-tag tag-gold">💬 เมนต์เลย</span>
            <span>คุณจับคู่แซ็คชาร์กับตัวไหน? EP หน้า: <b>Vidar</b> หรือ <b>Barbatos</b> ดีครับ!</span>
          </div>
        """,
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
    <div class="top-scrim"></div>
    <div class="bot-scrim"></div>
    <div class="top-hud">
      <div class="eyebrow-row">
        <div class="eyebrow-pill">GUNDAM ASSEMBLE · ST01-U04</div>
        <div class="step-pill">{scene['step']}</div>
      </div>
      <div class="headline">{scene['headline']}</div>
      <div class="sub-top">{scene['sub_top']}</div>
    </div>
    <div class="lower-card{' tall' if scene.get('tall') else ''}">
      {scene['card_html']}
    </div>
  </div>
</body>
</html>
"""
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_ep02_ov_"))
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
        out_path = OUT_DIR / sc["id"]
        render_overlay(browser, sc, out_path)
        print(f"Rendered {out_path.name} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
