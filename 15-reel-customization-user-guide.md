# Gundam Assemble — Creator Customization & Tuning User Guide

คู่มืออ้างอิงสำหรับปรับแต่ง **บทพูด (`storyline.json`)**, **จังหวะ/อารมณ์เสียง TTS (`Fenrir`)**, **สไตล์และขนาดซับไตเติล (`Band 3`)**, และ **ตำแหน่งหัวเรื่องไม่ให้บังหุ่น (`Band 1`)** สำหรับ EP 02 และตอนต่อๆ ไป

---

## 1. แผนผังไฟล์ที่ต้องแก้ (Quick File Map)

| อยากปรับอะไร? | แก้ไฟล์ไหน? (ตัวอย่าง EP 02 V4) | ต้องรันอะไรต่อ? |
| :--- | :--- | :--- |
| **บทพูด / วรรคตอน / อารมณ์เสียง** | [ep02-v2-storyline.json](file:///c:/Time/Project/Gundam%20Assemble/canva/Gundam%20Assemble/EP02/ep02-v2-storyline.json) (`vo_thai` / `vo_segments`) | รัน `prepare_ep02_v4_fenrir_audio.py` → อัปเดตเวลาใน manifest → `render_reel.py --skip-tts` |
| **ความเร็วเสียงเดิม (ไม่ต้องเจน TTS ใหม่)** | [prepare_ep02_v4_fenrir_audio.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/prepare_ep02_v4_fenrir_audio.py) (`--tempo 1.00` / `1.12`) | รัน `--trim-only --tempo <val>` → อัปเดตเวลาใน manifest → `render_reel.py --skip-tts` |
| **ตำแหน่ง/ขนาดหัวเรื่องด้านบน (Band 1)** | [generate_ep02_v4_top_overlays.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/generate_ep02_v4_top_overlays.py) (`band1_top`, `title_size`, `sub_size`) | รัน `generate_ep02_v4_top_overlays.py` → `render_reel.py --skip-tts` |
| **สไตล์และขนาดซับด้านล่าง (Band 3)** | [render_reel.py](file:///c:/Time/Project/Gundam%20Assemble/.agents/skills/gundam-assemble-reel-production/scripts/render_reel.py) (`ASS_HEADER`) & [ep02-v4-manifest.json](file:///c:/Time/Project/Gundam%20Assemble/canva/Gundam%20Assemble/EP02/ep02-v4-manifest.json) | `render_reel.py --skip-tts` |
| **จังหวะซับ / ช่องว่างระหว่างฉาก / BGM / SFX** | [ep02-v4-manifest.json](file:///c:/Time/Project/Gundam%20Assemble/canva/Gundam%20Assemble/EP02/ep02-v4-manifest.json) (`gap_between`, `ass_subs`, `overlays`) | `render_reel.py --skip-tts` |

---

## 2. การรีวิวบทพูด, `vo_thai` vs `vo_phonetic` และจังหวะหยุด

### ความต่างระหว่าง `vo_thai` กับ `vo_phonetic`
- **`vo_thai` (ไทยผสมอังกฤษจริง):** ใช้กับ **Gemini 3.8 Flash TTS (`Fenrir`)**, ซับไตเติลบนจอ, และบอร์ด HTML *(แก้เฉพาะช่องนี้เมื่อใช้เสียง `Fenrir`)*
- **`vo_phonetic` (คำอ่านไทยล้วน):** ใช้เฉพาะกับ **`edge-tts` (`th-TH-NiwatNeural`)** เท่านั้น

### เครื่องหมายและแท็กเว้นวรรคที่ `Fenrir` อ่านได้จริง
| สัญลักษณ์ใน `vo_thai` | ระยะหยุดโดยประมาณ | การใช้งาน |
| :--- | :---: | :--- |
| เว้นวรรค (` `) | `~0.05–0.10 วิ` | แยกคำในประโยคเดียวกัน |
| ลูกน้ำ (`,`) | `~0.15–0.22 วิ` | คั่นสแตตหรือลำดับ เช่น `เลือด 12, แค่ 7 VP, เริ่ม Timeline 2` |
| จุดไข่ปลา / จุด (`...` / `.`) | `~0.30–0.45 วิ` | หยุดหายใจสั้นๆ ก่อนขึ้นคำสำคัญ |
| ขึ้นบรรทัดใหม่ (`\n`) | `~0.45–0.65 วิ` | เปลี่ยนประเด็นภายในฉาก |
| `<short pause>` / `<long pause>` | หยุดสั้น / หยุดยาว | แทรกจังหวะหยุดเฉพาะจุดใน Gemini 3.8 TTS โดยไม่เปลี่ยนข้อความ |

- **เลี่ยงใน `vo_thai`:** `→` (เขียน `,` หรือ `แล้ว`), `+2`/`+1` (เขียน `บวก 2`/`บวก 1`), `:` ก่อนประโยคยาว (เปลี่ยนเป็น `...` หรือ `<short pause>`)

### เช็กลิสต์ 4 ข้อเวลาแก้บทให้ฟังทันที่ความเร็ว `1.00×`
1. **Read-Aloud Test:** อ่านออกเสียงด้วยจังหวะคุยปกติ ตรงไหนต้องรีบหายใจ ให้ใส่ `<short pause>` หรือตัดคำเชื่อมฟุ่มเฟือยออก
2. **1 วรรค = 1 ไอเดีย (`8–15` คำไทย):** อย่ายัดเกิน 2 ตัวเลขในวรรคเดียว (แยก `สแตต` → `อาวุธ 1` → `อาวุธ 2` เป็นคนละท่อน)
3. **พักก่อนคำแพง:** ใส่ `...` หรือ `<short pause>` หน้าชื่อสกิล/การ์ดสำคัญ (`...Checkmate`, `...Crimson Execution`, `...Zeong`, `...S-Tier`)
4. **โควตาความยาวรวม (`~65–72 วิ` ที่ `1.00×`):** `S01` ~15–22 คำ · `S02–S05` ~28–38 คำ/ฉาก · `S06` ~20–28 คำ

---

## 3. การคุมอารมณ์เสียงรายฉาก / รายประโยค (Gemini 3.8 Flash TTS)

> **กฎ Verbatim:** ห้ามพิมพ์คำสั่งอารมณ์อย่าง `(พูดตื่นเต้น)` ลงในเนื้อบท เพราะระบบจะอ่านคำนั้นออกเสียง — ต้องใส่ใน **`speech_metadata.style`** เท่านั้น (ดูลิสต์คำสั่งเต็มใน [THAI_TTS_VOICES.md](file:///c:/Time/Project/Gundam%20Assemble/scripts/THAI_TTS_VOICES.md))

### โครงสร้าง `vo_segments` สำหรับเปลี่ยนอารมณ์กลางฉากเดียว
```json
{
  "id": "S03",
  "vo_segments": [
    {
      "style": "calm and informative, moderate steady pace, clear enunciation",
      "text": "มาดู 3 สกิลก่อนเข้าคอมโบครับ <short pause> Checkmate จ่าย 1 Energy แม่น บวก 2 แถมลบอัปเกรด"
    },
    {
      "style": "excited, punchy gamer tone",
      "text": "<short pause> พอเล่นจริงให้อ้อมข้างครับ กด Checkmate, ยิง Bazooka เอาฟรี Dash, แล้วพุ่งเตะชิ่งหนีเลย!"
    },
    {
      "style": "firm, serious warning tone, speaking slowly",
      "text": "<short pause> ห้ามเอาไปชนตรงๆ นะครับ!"
    }
  ]
}
```
- **สูตรเขียน `style`:** `[Emotion/Vibe], [Pacing], [Pitch/Prosody]`
  - อธิบายสแตตให้ฟังทัน: `"calm and informative, moderate steady pace, clear enunciation"`
  - เน้นจุดพีคคอมโบ/การ์ด: `"excited, punchy gamer tone, bold climax emphasis"`
  - เตือนข้อควรระวัง: `"firm, serious warning tone, speaking slowly"`
  - ปิดคลิป: `"warm, casual, friendly closing tone"`

---

## 4. สไตล์และขนาดซับไตเติล Band 3 (`render_reel.py` + `manifest.json`)

### ค่ามาตรฐานปัจจุบัน (EP 02 V4 — Style A)
ตั้งค่าใน [render_reel.py](file:///c:/Time/Project/Gundam%20Assemble/.agents/skills/gundam-assemble-reel-production/scripts/render_reel.py) (`ASS_HEADER`) และ [ep02-v4-manifest.json](file:///c:/Time/Project/Gundam%20Assemble/canva/Gundam%20Assemble/EP02/ep02-v4-manifest.json):
- **Default Style (`Style A: SubLine`):** ตัวหนังสือไร้กรอบขอบดำหนา เห็นหุ่นและลูกเต๋าชัดเจน (`Prompt SemiBold`, **`70 px`**, `BorderStyle=1`, `Outline=6.0`, `Shadow=3.5`, `pos=[480, 1215]`)
- **Climax Style (`SubClimax` — ใช้ไม่เกิน 1–2 ช็อตต่อคลิป):** `Kanit ExtraBold`, **`82 px`**, `Outline=6.5`, `Shadow=4.0` (เช่น `S03` `"พุ่งเตะแล้วชิ่ง!"` และ `S06` `"ระดับ S-TIER!"`)
- **Display Mode:** `"soft_typewriter"` (`chunk_fade_ms: 120`, ไฮไลต์สีทอง `&H0041B8F5&` = `#F5B841`) — หรือเปลี่ยนเป็น `"karaoke_highlight"` (โชว์เต็มประโยคแล้วย้ายสีทองตามคำ) / `"read_along"` ได้ใน `ass_defaults`
- **ข้อควรระวังเมื่อใช้ `70 px`:** พื้นที่ปลอดภัยแนวนอนคือ `X: 85–875 px` (กว้าง `790 px`) ดังนั้นแต่ละบรรทัดควรกระชับไว้ที่ **`<= 24–27` ตัวอักษร (`3–5` คำไทย)** และมี `\N` คั่นไม่เกิน `2` บรรทัด

### สรุป 5 สไตล์ที่เคยทดสอบ (กรณีอยากเปลี่ยนจาก Style A)
- **A · `SubLine` *(ใช้อยู่)*:** ไร้กรอบ ขอบดำหนา คลีนสุด
- **B · Unified Glass Pill:** การ์ดมุมมนชิ้นเดียว (`\p1` vector shape) + เส้นขอบทองบาง *(แก้ปัญหา `SubBox` เดิมที่ `BorderStyle=3` + `&H44` ทำกล่อง 2 บรรทัดซ้อนทับตรงกลาง)*
- **C · Soft Gradient Scrim:** แถบเงาไล่ระดับจางๆ ไร้ขอบหลังตัวหนังสือ
- **D · Mecha Tactical HUD:** การ์ดกระจกมืดชิ้นเดียว + แถบตั้งสีทองด้านซ้าย
- **E · Solid Opaque Sticker:** `BorderStyle=3` แบบทึบ `100%` (`&H000A0C10&`) ไม่มีรอยต่อเข้มตรงกลาง

---

## 5. การปรับตำแหน่ง Band 1 ไม่ให้บัง Key Visual (หุ่น / การ์ด)

ใน [generate_ep02_v4_top_overlays.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/generate_ep02_v4_top_overlays.py) แต่ละฉากปรับความสูงและขนาดฟอนต์แยกกันได้ผ่าน 3 คีย์:
- **`band1_top`** *(ค่าปกติ `292` px)* — ระยะจากขอบบน `1080×1920` (Safe zone แพลตฟอร์มคือ `Y >= 290 px` แต่ถ้า Key Visual สูงขึ้นมา สามารถขยับขึ้นเฉพาะฉากได้โดยเช็กไม่ให้ชน UI ด้านบนเกินไป)
- **`title_size`** *(ค่าปกติ `58` px)* — ขนาดหัวข้อ `Kanit ExtraBold`
- **`sub_size`** *(ค่าปกติ `32` px)* — ขนาดบรรทัดรอง `Prompt SemiBold`

### ค่าที่ผ่าน QA แล้วใน EP 02 V4 (`S01`–`S06`)
| ฉาก | `band1_top` | `title_size` / `sub_size` | เหตุผลการวางตำแหน่ง |
| :-: | :-: | :-: | :--- |
| **S01** | `235 px` | `58 / 32 px` | พ้นบาซูก้า Zaku II แม้ช่วงท้าย Ken Burns zoom-in |
| **S02** | `250 px` | `58 / 32 px` | พ้นบาซูก้า Zaku II เหนือโต๊ะเครื่องมือ |
| **S03** | `130 px` | `52 / 28 px` | คลิป `ep02-s02.mp4` หุ่น 2 ตัวสูงถึง `Y ≈ 288 px` จึงย่อและดันขึ้นไปเคลียร์หัวทั้งคู่ |
| **S04** | `292 px` | `58 / 32 px` | การ์ด Bandai เริ่มที่ `Y = 565 px` มีระยะห่างเหลือเฟือ |
| **S05** | `255 px` | `58 / 32 px` | พ้นปืน Vidar (`93 mm`) และดาบ RX-78-2 |
| **S06** | `292 px` | `58 / 32 px` | พ้นหัวและบาซูก้า Zaku II เต็มตัว |

---

## 6. ชุดคำสั่งที่ใช้บ่อย (Copy-Paste PowerShell)

### 1) รีบิลด์บอร์ด HTML Storyline Review หลังแก้ JSON
```powershell
python "c:\Time\Project\Gundam Assemble\.agents\skills\gundam-assemble-reel-production\scripts\build_storyline_review.py" --root "c:\Time\Project\Gundam Assemble" --input "canva/Gundam Assemble/EP02/ep02-v2-storyline.json" --output "canva/Gundam Assemble/EP02/ep02-v2-storyline-review.html"
```

### 2) ปรับสปีดเสียง Fenrir โดยไม่เสียโควตา TTS (`--trim-only`)
```powershell
python "c:\Time\Project\Gundam Assemble\scripts\prepare_ep02_v4_fenrir_audio.py" --trim-only --tempo 1.00
```

### 3) เรนเดอร์ภาพ Band 1 + Card Overlays ใหม่
```powershell
python "c:\Time\Project\Gundam Assemble\scripts\generate_ep02_v4_top_overlays.py"
```

### 4) เรนเดอร์ Draft MP4 + SRT + ASS (Local $0)
```powershell
python "c:\Time\Project\Gundam Assemble\.agents\skills\gundam-assemble-reel-production\scripts\render_reel.py" --root "c:\Time\Project\Gundam Assemble" --manifest "c:\Time\Project\Gundam Assemble\canva\Gundam Assemble\EP02\ep02-v4-manifest.json" --skip-tts
```

### 5) ตรวจ Spec + ดึงแผ่น QA 8 เฟรม (`audit_reel_mp4.py`)
```powershell
python "c:\Time\Project\Gundam Assemble\.agents\skills\social-reel-qa\scripts\audit_reel_mp4.py" --input "c:\Time\Project\Gundam Assemble\canva\Gundam Assemble\EP02\EP02-V4-Gundam-Assemble-DRAFT.mp4" --sheet "c:\Time\Project\Gundam Assemble\canva\Gundam Assemble\EP02\qa_sheet.jpg"
```
