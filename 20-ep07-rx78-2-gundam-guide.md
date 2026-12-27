# Gundam Assemble — EP 07 Production Guide (✅ FINAL DELIVERED — Rev 8.2 · Statistical Showdown Style)

**Unit Focus:** `ST01-U01` **Gundam (RX-78-2 · Legendary Hero)** · **Format:** `9:16` Vertical Statistical Showdown Short (`1080×1920`, `30 fps`, **`85.28s` @ `1.05×`**, **5 Scenes**, **`0 cr` Flow**)  
**Status:** ✅ **FINAL DELIVERED (`Rev 8.2` · `EP07-Gundam-Assemble-FINAL.mp4` · `0` Blockers, `0` Findings)**  
**Reusable Skill:** [gundam-stat-showdown-analysis](./.agents/skills/gundam-stat-showdown-analysis/SKILL.md) · **Playbook:** [statistical-showdown-playbook.md](./.agents/skills/gundam-assemble-reel-production/references/statistical-showdown-playbook.md)

---

## 1. ไฟล์งาน Final & ผลตรวจ QA

- **Final MP4 (`1080×1920`, `30 fps`, `85.28s`, `1.05×`):** [EP07-Gundam-Assemble-FINAL.mp4](./canva/Gundam%20Assemble/EP07/EP07-Gundam-Assemble-FINAL.mp4)
- **Captions & Manifest:** [EP07-Gundam-Assemble-FINAL.ass](./canva/Gundam%20Assemble/EP07/EP07-Gundam-Assemble-FINAL.ass) · [EP07-Gundam-Assemble-FINAL.srt](./canva/Gundam%20Assemble/EP07/EP07-Gundam-Assemble-FINAL.srt) · [ep07-manifest.json](./canva/Gundam%20Assemble/EP07/ep07-manifest.json)
- **Gate 2 Review Records:** [ep07-storyline.json](./canva/Gundam%20Assemble/EP07/ep07-storyline.json) · [ep07-storyline-review.html](./canva/Gundam%20Assemble/EP07/ep07-storyline-review.html)
- **Final Visual & Stacked-Thai QA:** [qa_ep07_final_sheet.jpg](./canva/Gundam%20Assemble/EP07/qa_ep07_final_sheet.jpg) · [qa_ep07_final_textbox.png](./canva/Gundam%20Assemble/EP07/qa_ep07_final_textbox.png)
- **Stats Source:** [ANALYTICS_SUMMARY.md](./database/analytics/ANALYTICS_SUMMARY.md) · [gundam_stats_engine.py](./scripts/gundam_stats_engine.py) (`n = 100,000`, seed `20261226`, max 1 Tactics Card/activation)

---

## 2. Locked Pronunciation Standards (Applied in `EP 07` & Saved Globally)

| Term | Spoken TTS Lock | On-Screen Display |
| :--- | :--- | :--- |
| **`RX-78-2`** | **`อาร์เอ็กซ์ เจ็ดสิบแปด ขีด สอง`** | `RX-78-2` |
| **`Char's Zaku II`** | **`ซากุทูของชาร์`** (`Zaku` = **`ซากุ`**) | `Char's Zaku II` |
| **`%`** | **`เปอร์เซ็นต์`** *(เขียนคำเต็มใน `vo_segments`)* | `%` |
| **`HP` / `One-Shot` / `Epic Shot`** | `เอชพี` / `วันช็อต` / `อีปิกช็อต` | `HP` / `One-Shot` / `Epic Shot` |
| **Closing CTA** | **`"ตอนหน้า"`** *(ไม่ล็อกเลขตอน)* | `ตอนหน้า` |

---

## 3. Animated Showdown Assets `9:16` (`$0` Local HarfBuzz/Chromium + FFmpeg `30 fps`)

| Scene | Preview PNG (`9:16`) | Animated Motion MP4 | Spoken Thai VO (`Rev 8.2`) |
| :-: | :--- | :--- | :--- |
| **`S01`** | [ep07-s01-vs-intro-9x16.png](./assets/analytics-charts/ep07-s01-vs-intro-9x16.png) | [ep07-s01-vs-intro-anim.mp4](./assets/ep07-visuals/stat-animations/ep07-s01-vs-intro-anim.mp4) | *"คอมโบ Epic Shot ของ RX-78-2 จะมีโอกาส One-Shot Char's Zaku II HP 12 ได้กี่ %?! มาจำลองให้ดูทุกกรณีครับ!"* |
| **`S02`** | [ep07-s02-range3-diagram-9x16.png](./assets/analytics-charts/ep07-s02-range3-diagram-9x16.png) | [ep07-s02-range3-anim.mp4](./assets/ep07-visuals/stat-animations/ep07-s02-range3-anim.mp4) | *"เริ่มที่ตัวคอมโบกันเลย: การ์ด Epic Shot ของ RX-78-2 ยิงไกล 5 ช่อง เริ่ม 7 เต๋า — ถ้ามีเพื่อนยืนใกล้ในระยะ 3 ช่อง จะบวกเพิ่มตัวละ 2 เต๋า เป็นสูงสุด 11 เต๋าครับ!"* |
| **`S03`** | [ep07-s03-epic-shot-allies-9x16.png](./assets/analytics-charts/ep07-s03-epic-shot-allies-9x16.png) | [ep07-s03-allies-anim.mp4](./assets/ep07-visuals/stat-animations/ep07-s03-allies-anim.mp4) | *"จำลองแบบไม่มี Upgrade เทียบ Char's Zaku II HP 12: คนเดียว 7 เต๋า = 0%, เพื่อน 1 ตัว 9 เต๋า = 0%! ต้องครบ 2 ตัวเป็น 11 เต๋า — แต่ต้องทอยเข้าอย่างน้อย 10 จาก 11 ลูกพร้อมติดคริ โอกาสเลยแค่ 11% ครับ!"* |
| **`S04`** | [ep07-s04-upgrade-vs-fracture-9x16.png](./assets/analytics-charts/ep07-s04-upgrade-vs-fracture-9x16.png) | [ep07-s04-boosters-anim.mp4](./assets/ep07-visuals/stat-animations/ep07-s04-boosters-anim.mp4) | *"แล้วถ้าอยากให้ดับชัวร์ต้องทำไง? ใส่ 1 Strength Upgrade ได้ 24.5%, ใส่ 2 ชิ้นได้ 41.1%! แต่ถ้าเพื่อนแปะ Fracture บวก 3 ดาเมจก่อน แค่ 9 เต๋าก็พุ่งเป็น 42.7% แล้ว และถ้าครบ 11 เต๋า โอกาสยิงดับทะลุ 75.2% เลยครับ เจอ Shield 1 ใบก็ยัง 54.4%!"* |
| **`S05`** | [ep07-s05-verdict-summary-9x16.png](./assets/analytics-charts/ep07-s05-verdict-summary-9x16.png) | [ep07-s05-verdict-anim.mp4](./assets/ep07-visuals/stat-animations/ep07-s05-verdict-anim.mp4) | *"สรุปจากตัวเลขจริง — RX-78-2 One-Shot Char ในนัดเดียวเป็นไปได้จริงครับ สูงสุดถึง 75% ถ้าแปะ Fracture ช่วย แต่ตอนเล่นจริงเกิดขึ้นค่อนข้างยาก เพราะต้องพาเพื่อน 2 ตัวมายืนใกล้ๆ ในระยะ 3 ช่อง แถมเสี่ยงโดน AOE กวาด! ตอนหน้าอยากให้คำนวณคอมโบตัวไหน เมนต์บอกได้เลยครับ!"* |

### Closed-Form Verification (`11 เต๋า`, ไม่มี Upgrade/ดีบัฟ vs `12 HP`)
- `10` Hits + `>= 1` Crit (`12` dmg): **`9.00%`** · `11` Hits + `>= 1` Crit (`13` dmg): **`1.93%`**
- **รวม = `10.93% ≈ 11.0%`** *(ตรงกับ Monte Carlo `100,000` รอบเป๊ะ!)*

## 4. Revision Log
- **`Rev 8.2` (`2026-12-27`):** ปรับ `S01` เป็น `"จะมีโอกาส One-Shot Char's Zaku II HP 12 ได้กี่ %?!"` · ล็อก `RX-78-2` = `"อาร์เอ็กซ์ เจ็ดสิบแปด ขีด สอง"` · ความเร็ว **`1.05×`** (`atempo=1.05`) · บันทึก Pronunciation Lock & Progression ลง `thai-content-and-canva-guide.md`, `thai-voiceover-director-qa`, `19-ep07-10`, และ `21-channel-statistical-pivot-blueprint.md`
- **`Rev 8.1` (`2026-12-26`):** แก้ไข `S01` + ล็อก `RX-78-2` + ปรับ `1.05×` → `84.49s` (`0` blockers, `0` findings)
- **`Rev 8` (`2026-12-26`):** นำดีไซน์ *Mathhammer Showdown* (`HZCWxaT2C1w`) มาใช้เต็มรูปแบบ + สร้างสกิล `gundam-stat-showdown-analysis`
