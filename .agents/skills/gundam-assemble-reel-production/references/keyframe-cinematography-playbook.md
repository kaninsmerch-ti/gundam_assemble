# Keyframe & Video Cinematography Playbook (`9:16` *Gundam Assemble* Reels)

คู่มือมาตรฐานสำหรับออกแบบ **Start / End Keyframe (`9:16`)** และ **Video Camera Movement / Animation / Transitions (ระบบ 5 ระดับ)** เพื่อหลุดจาก "มุมแคตตาล็อก Bandai `25°–40°`" เดิมๆ โดยยังคงยึดกฎ **`AGENTS.md` Rigid Plastic Statue Lock**, สเกลจริง `~1/360` ([`database/miniature_scale_reference.md`](../../../../database/miniature_scale_reference.md)), **Safe Zone Band 1 (`Y: 290–465`) / Band 2 (`Y: 470–1080`) / Band 3 (`Y: 1090–1330`)**, และงบ **`24–48 cr/EP`** 100%

> ใช้คู่กับ [Miniature Visual References](./miniature-visual-references.md) (แหล่งไฟล์ Bandai + Protocol เจนภาพ) และ [Overlay Safe Zones & Design](./overlay-safe-zones-and-design.md)

---

## 1. กฎบังคับ 4 ข้อสำหรับทุก Keyframe Prompt (Explicit Camera Coordinates)

เพื่อให้ AI ไม่ดึงมุมก้ม `30°` จากรูป Packshot อ้างอิงมาใช้ซ้ำ ให้ระบุ **พิกัดกล้องจริง** ในทุก Prompt:
1. **ความสูงเลนส์จากพื้นแมท (เป็น `mm`) + มุมก้ม/เงย (`pitch°`):** เช่น `lens resting 8mm above the hex mat, pitched upward +15°` หรือ `strictly 90° perpendicular bird's-eye orthographic flat-lay`.
2. **ทางยาวโฟกัส (เป็น `mm`) + ระดับการครอป:** เช่น `100mm true macro tight crop filling 80% of Band 2; hex base cropped out` หรือ `24mm wide-macro probe-lens`.
3. **จัดเฟรมรับ Safe Zone ตั้งแต่ต้น:** จงใจให้จุดโฟกัสหลักของหุ่นอยู่ใน **Band 2 (`Y: 470–1080 px` / `~26%–60%` ของความสูงจอ)** และปล่อยพื้นที่บน (`Y: 0–465`) กับล่าง (`Y: 1090–1920`) เป็นเงามืด/โบเก้นุ่มๆ เพื่อให้ตัวหนังสือ Band 1 และแคปชัน Band 3 อ่านชัดโดยไม่ต้องปูแถบสีเทาทึบทับ
4. **ล็อกวัตถุ & Rigid Statue Clause:** แปะ `RIGID PLASTIC STATUE LOCK` + **`SINGLE-BASE FOOTPRINT`** + **`glossy jet-black 20mm 10-sided D10 dice (numbers 0–9, NEVER D20/D6)`** เสมอ

---

## 2. 12 มุมมอง Keyframe มาตรฐาน (3 แกน)

### แกน A — เปลี่ยนองศาและระยะเลนส์ (Angle & Lens Breakouts)

| ID | ชื่อมุมมอง | สูตรพิกัดกล้อง (Explicit Prompt Cue) | ช่องซีนที่เหมาะ | Pose-Lock |
| :---: | :--- | :--- | :---: | :---: |
| **`#1`** | **True Worm's-Eye Probe-Lens (`0°–5°`)** | `24mm wide-macro probe-lens resting ~8mm off the GM01/GM02 hex mat, pitched upward +15°; hex horizon in lower third so the mini towers vertically into Band 2.` | `S01` Hook ตัวสูง/บอส (`Epyon`, `Vidar`, `Sazabi`, `Dark Gundam`) | 🟢 สูงมาก |
| **`#2`** | **Extreme Macro Cutaway (`100mm`)** | `100mm true macro tight close-up filling ~80% of Band 2 on upper torso, head V-fin/mono-eye, and primary weapon/claws. Black hex base intentionally cropped OUT of lower frame. Ultra-shallow bokeh top & bottom.` | `S02` อาวุธ / `S03` จุดเด่นสกิล | 🟢 สูง |
| **`#3`** | **True `90°` Orthographic Flat-Lay** | `Strictly 90° perpendicular bird's-eye orthographic top-down camera pointing straight down at the hex mat (NOT 45°). Flat symmetrical hex grid geometry across entire frame. Neat tactical loadout (mini + black D10 dice + TO01 tokens). Soft dark vignette top & bottom.` | `S02` ระยะยิง/เดิน / `S04` พื้นหลังการ์ด | 🟢 สูงสุด |
| **`#4`** | **3-Layer Foreground Peek-Through** | `Out-of-focus foreground prop near lens (clean lower-tier TE01/ST01 terrain hex edge or blurred glossy black 20mm D10 die) framing the lower-left edge → razor-sharp solo hero in middleground Band 2 → blurred dark hex battlefield behind.` | `S01` ลอบสังหาร/สไนเปอร์ / `S03` คอมโบ | 🟢 สูง |
| **`#5`** | **True High-Ground Overlook (`TE01` หรือ `ST01` Riser)** | `Mount hero on authentic official Bandai terrain ONLY (see Section 2B below — flush single-hex top mount on TE01, OR single 48×42mm black base resting atop flat brown ST01 cardboard riser). Low 3/4 upward view or over-the-shoulder overlook.` | `S01` / `S03` ยูนิตบิน/Hover/ยิงไกล | 🟡 ปานกลาง |
| **`#6`** | **Subtle Dutch Tilt (`8°–12°`)** | `8–12° canted horizon line so hex grid edges run diagonally across the frame (never > 15° so text bands stay balanced). Pair with #1 Worm's-Eye or macro close-up.` | `S01` Hook สายคลั่ง/ปะทะ (`Barbatos`, `Epyon`, `Red Gundam`) | 🟢 สูง |

### แกน B — เปลี่ยนแสงและบรรยากาศ (Lighting & Atmosphere)

| ID | ชื่อมุมมอง | สูตรพิกัดกล้อง & แสง (Explicit Prompt Cue) | ช่องซีนที่เหมาะ | Pose-Lock |
| :---: | :--- | :--- | :---: | :---: |
| **`#7`** | **Backlit Rim Silhouette Reveal** | `Strong backlighting in faction hue (emerald-cyan, crimson, gold) piercing a light wisp of tabletop haze behind the mini, carving crisp rim outlines around wings/V-fin/weapon. Front armor retains ~35–45% subtle bounce detail so sculpt reads clearly on phones (NOT a flat 0% black cutout).` | `S01` Hook เปิดตัว / `S06` Verdict โปสเตอร์ | 🟢 สูงมาก |
| **`#8`** | **Dual-Tone Split-Gel Chiaroscuro** | `Rotated front-right 3/4 macro angle (distinct from left-facing Bandai packshot, NOT mirrored). Hard dual-gel split lighting: icy cyan-teal key from left vs. fiery crimson-amber rim from right, crisp dark shadow across hex mat.` | `S03` ข้อดี vs ข้อระวัง / `S06` Portrait | 🟢 สูงมาก |
| **`#9`** | **Directional Hangar Beam Slash** | `Hard narrow diagonal strip-light beam (gobo slash) lighting ONLY the solo miniature and its immediate hex cell inside Band 2 on dark GM02 space mat; upper 26% and lower 32% fall naturally into deep shadow.` | `S04` ฉากหลังการ์ด (ไม่ต้องปู scrim ทึบ!) | 🟢 สูงสุด |

### แกน C — สเกลจริง & บรรยากาศโต๊ะฮอบบี้ (Tactile Scale & Desk POV)

| ID | ชื่อมุมมอง | สูตรพิกัดกล้อง & พร็อพ (Explicit Prompt Cue) | ช่องซีนที่เหมาะ | Pose-Lock |
| :---: | :--- | :--- | :---: | :---: |
| **`#10`** | **Fingertip / Scale-Anchor Hook** | `50mm f/2.2 desk close-up: adult thumb & index fingertip (~16–18mm wide = ~1/3 of 48×42mm hex base) gently pinching base rim, lifting tiny ~1/360 mini near eye level in Band 2. Blurred ~44mm paint jar & fine brush on GM01 mat below. NEVER inflate to 1/144 HG size.` | `S01` คลิปมือใหม่ / รีวิวความคุ้ม / ตัวจิ๋วหรือตัวใหญ่พิเศษ | 🟡 ปานกลาง *(แนะนำภาพนิ่ง `$0` KB หรือถ่ายมือถือจริง)* |
| **`#11`** | **Physical Card Stand Backdrop** | `Solo hero sharp in foreground-center Band 2; sleeved official Tactics Card (63×88mm = ~1.6× MS body) or Unit Card (100×148mm) upright in a clear acrylic stand directly behind, softly blurred (f/1.4–f/1.8) so artwork frames the unit cleanly without garbled AI text.` | `S01` / `S06` ฟีลนักสะสม | 🟡 ปานกลาง |
| **`#12`** | **Hobbyist / Opponent-Seat POV** | `Low player-eye-level tabletop view across desk: edge of green self-healing cutting mat, matte-black hex leather dice tray with 2 glossy black 20mm 10-sided D10 dice (0–9), and TL01/TL02 Timeline strip in peripheral bokeh. Warm tungsten hobby-room lamp.` | `S02` เดิน+ทอยเต๋า / `S05` ทีม 3 ตัวพร้อมรบ | 🟡 ปานกลาง *(เช็ก 5 เฟรมถ้ามีมือ/เต๋าขยับ)* |

---

## 2B. Official Bandai Terrain Fidelity Rule (บังคับใช้กับ `#4` และ `#5`)

ห้ามปล่อยให้ AI ปั้นก้อนหินแฟนตาซี เส้นสายไฟเละๆ หรือฐานซ้อนสองชั้น! ให้เลือกอ้างอิงเฉพาะ **Terrain จริงของ Bandai 2 ระบบ** เท่านั้น:

| ระบบ Terrain | ไฟล์อ้างอิงจริง | ลักษณะที่ต้องตรง 1:1 | กฎการวางฐานหุ่น (CRITICAL) |
| :--- | :--- | :--- | :--- |
| **Mode A — `TE01` Plastic Rocky Area** *(แนะนำสำหรับช็อตพรีเมียม / `S03`)* | `TE01-rocky-terrain-painted.jpg`, `TE01-tabletop-setup-with-st01.jpg` | โมดูลหน้าผาหิน `1-hex` / `2-hex` / `3-hex` แบบขั้นบันได (`~35–40 mm` ต่อชั้น) **ฝาบนเป็นแผ่นหกเหลี่ยมพลาสติกสีดำด้านมี 7 รูเสียบ** ผนังหินน้ำตาล-เทามี **โครงเหล็กถัก (truss) สีเทา/เหลือง** เล็กๆ เรียบร้อย (ห้ามเส้นดำเลอะหรือลายเส้นเนื้อแดงแปลกๆ) | **Clean Single-Hex Mount:** เสียบเสา/เท้าของหุ่น **ลงรูกลางของฝา `TE01` โดยตรง** หรือวางฐาน `48×42 mm` **เพียง 1 ฐานแนบสนิท (flush)** กลางช่องหกเหลี่ยมบน `TE01` — ห้ามลอย/เอียง/เบี้ยวหรือซ้อนฐานหนาเกินจริง |
| **Mode B — `ST01` Cardboard Hex Risers** *(แนะนำสำหรับรีวิวมือใหม่ `ST01`-only)* | `GM01-tabletop-setup-example.jpg`, `ST01-box-cover-and-board.jpg` | แผ่นหกเหลี่ยมกระดาษแข็งแบนสีน้ำตาลเข้ม (ขอบเส้นบางสีครีม/ขาว) เสียบตั้งบนขากระดาษพิมพ์ลายหินสีน้ำตาล (1–3 ชั้น) | วาง **ฐานหกเหลี่ยมสีดำ `48×42 mm` ของหุ่น 1 ฐาน** ลงกลางแผ่นกระดาษน้ำตาลด้านบนให้พอดี |

---

## 3. 2-Step Angle Break Protocol (`0` เครดิต `Nano Banana 3`)

หากเจนรอบแรกแล้วยังติดมุมแคตตาล็อกก้ม `30°`:
1. นำภาพแรกเข้า Google Flow **`Mode: Image`** (`Nano Banana 3`, **`0` เครดิต**)
2. สั่งหมุน/กดกล้องโดยล็อกท่าหุ่นเดิม:
   > `Move the camera lens down to 8mm above the hex mat looking upward +15 degrees [OR rotate camera 45–90 degrees right to front-right 3/4 view / move straight overhead 90° flat-lay]. Keep the exact solid painted plastic Gundam Assemble miniature sculpt, pose, weapon orientation, and single 48×42mm black hex base 100% frozen and unchanged (NOT mirrored).`

---

## 4. Visual QA Guardrails & Status จากการทดสอบจริง (Approved Standards: `01`–`08`)

> **สถานะการอนุมัติ:** ผู้ใช้อนุมัติมาตรฐาน Keyframe ครบทั้ง 8 แบบ (`01`–`08`, ครอบคลุม `#1`–`#12`) — **`03` OK, `06` OK, `04` ปรับบังคับ Terrain จริงตาม Section 2B**

- **`#4`/`#5` Official Terrain & Flush Mount:** ต้องตรวจเทียบ `TE01-rocky-terrain-painted.jpg` / `GM01-tabletop-setup-example.jpg` ทุกครั้ง — **ห้ามฐานดำซ้อน 2 ชั้น**, **ห้ามโครงเหล็ก/หินละลายเป็นเส้นดำเละ**, และ **ห้ามหุ่นอื่นจากรูปกลุ่ม `TE01` หลุดเข้ามา** ในซีน Solo Hero
- **`#7` Backlit Silhouette:** อย่ากดหน้าหุ่นดำ `0%` — เหลือแสงสะท้อนด้านหน้า **~`35–45%`** จะดูเป็นโปสเตอร์หนังและอ่านรายละเอียดหุ่นบนจอมือถือได้ดีกว่า
- **`#8`/`#9` Anti-Mirror Check:** เปรียบเทียบ **มือที่ถืออาวุธและองศาหาง/ปีก/ปืนซ้าย-ขวา** กับรูป Bandai ต้นฉบับเสมอ เพื่อยืนยันว่าเป็นมุมหมุน 3 มิติจริง **ไม่ถูกกลับด้านซ้าย-ขวา (Mirror)** แบบเคสเทสต์ `06`
- **`#11` Physical Card Stand:** โมเดล AI มักพิมพ์คำเล็กๆ บนการ์ดเพี้ยน (เช่น `"RESPONBE"` แทน `"RESPONSE"`) → ตั้ง **`f/1.4–f/1.8` เบลอหลังให้ลึกขึ้น** หรือถ่ายด้วยการ์ดพิมพ์จริง
- **`#12` Desk POV / ถาดเต๋า:** AI ชอบแอบวาดเต๋า **`D20`** (`15`, `11`, `10`, `8`, `6`) แทน **`D10`** (`0–9`) → ตรวจจำนวนหน้าลูกเต๋าทุกภาพก่อนอนุมัติ Gate 3 เสมอ
- **ตรวจ Pose & Base:** เท้าหรือเสาใส/ดำต้องอยู่กลางฐานหกเหลี่ยม `48×42 mm` **เพียง 1 ฐาน** และต้องไม่มีหุ่นตัวอื่นแอบโผล่มาในซีน Solo Hero (`S01/S02/S03/S04/S06`)

---

## 5. Video Camera Movements, `Start → End` Twin-Frame Moves & Editing Transitions (ระบบ 5 ระดับ — Approved)

> **กฎคุมงบ, Pose-Lock & One-Way Motion:** ทุกการเคลื่อนไหวต้องใช้เฉพาะ **กล้อง / แสง / พร็อพภายนอก** (ห้ามใส่ action verb กับหุ่น!) และใช้ `Flow Agent: OFF`, `Mode: Video -> Frames`, `Omni 1.2 Flash 720p`, `9:16`, `x1` + ดาวน์โหลด **`1080p Upscaled` (`0 cr`)**  
> **กฎ One-Way Motion & Hold (ห้าม Ping-Pong ซูมเข้า-ออกซ้ำ!):** ทุกคลิปวิดีโอต้องเล่นเดินหน้า **ครั้งเดียวจบ** (เช่น ซูมเข้า `setpts <= 1.65x` แล้ว **หยุดค้างที่เฟรมสุดท้ายนิ่งๆ ด้วย `tpad=stop_mode=clone`**) — ห้ามวน `ping-pong` ซูมเข้า-ออกซ้ำไปซ้ำมา!

### Tier 1 — `$0` Local Post-Production Motion (`render_reel.py` / FFmpeg / HyperFrames)

| Motion | หน้าตาการเคลื่อนไหว | เหมาะกับ Keyframe | สถานะใน `render_reel.py` |
| :--- | :--- | :--- | :--- |
| **Slow Push-In / Pull-Out** | ซูมเข้า `1.00 → 1.07` หรือถอยออก `1.08 → 1.00` แบบ ease-out นุ่มๆ | `#1`, `#3`, `#9`, `#10` | **มีแล้ว** (`zoom_in_slow`, `zoom_out_slow`) |
| **Lateral Macro Drift** | เลื่อนแพนซ้าย→ขวา หรือ บน→ล่าง ช้าๆ ตามแนวอาวุธ/ลาย Hex | `#2` Extreme Macro, `#3` Flat-Lay | Optional upgrade (`pan_x` / `pan_y`) |
| **Damped Impact Micro-Shake** | สั่นเฟรมสั้นๆ `±6 px` นาน `6f` (`0.2s`) จังหวะ `S-TIER` / `A-TIER` ป๊อปชนจอ | `S01` Hook / `S06` Verdict | Optional upgrade (FFmpeg expr + SFX) |
| **Focus-Snap / Glow Sweep** | เปิดเฟรมเบลอสั้น `0.15s` → คมกริบ หรือแสงเส้นบางๆ พาดจังหวะเปลี่ยนการ์ด | `#2`, `#9`, `S04` Cards | Optional upgrade (FFmpeg / HyperFrames) |
| **2.5D Depth Parallax** | แยก Foreground (เงาหิน/ข้อความ) กับ Background ให้เลื่อนต่างความเร็ว | `#1`, `#4`, `#10` | ทำได้ใน HyperFrames / PNG layer |

### Tier 2 — Single-Frame Google Flow `Video -> Frames` (`4s` = `12 cr`)

1. **Probe-Lens Mat-Level Glide / Pedestal Tilt-Up** — กล้องระดับพื้นแมท `8 mm` เลื่อนเข้าหาฐาน + เงยขึ้นเบาๆ ตามความสูงหุ่น (`Epyon 111mm`, `Vidar 93mm`).
   - *Safe verb:* `low probe-lens glides forward 2 inches across hex mat while gently tilting upward 6 degrees`
2. **Macro Push-In / `10°–15°` Micro-Arc** — หมุนโค้งรอบหุ่นเบาๆ `10°–15°` เกิด parallax ของปีก/ดาบ/เสา `TE01` โดย Pose ไม่เพี้ยน (`S02` / `S03`).
3. **Foreground-Occlusion Parallax Slide** — กล้องเลื่อนขนานด้านข้างช้าๆ ให้เสาหิน `TE01` หรือเต๋า `D10` ฉากหน้าเลื่อนผ่านหน้าเลนส์เปิดเผยหุ่น (`#4` Peek-Through).
4. **Optical Rack-Focus Pull** — ล็อกกล้องนิ่ง เปลี่ยนระยะโฟกัสจากพร็อพฉากหน้า (โทเค็น Energy / เต๋า `D10` / ปลายกรงเล็บ) → ตา/V-Fin หุ่น.
5. **Backlit Haze & Rim-Light Shimmer** *(ปลอดภัย Pose-Lock 100%)* — กล้องแทบนิ่ง (`micro push-in 3%`) ให้ไอหมอกด้านหลังลอยผ่าน Backlight + แสงขอบปีกวูบวาบ (`#7`).

### Tier 3 — Precision `Start → End` Twin-Frame Flow Moves (`4s–6s` = `12–18 cr` + `0 cr` End Frame)

| เทคนิค `Start → End` | `Start` Frame (`0 cr`) | `End` Frame (`0 cr` edit จาก Start) | ผลลัพธ์ที่ได้ |
| :--- | :--- | :--- | :--- |
| **1. Lighting-Shift Reveal** ⭐ | `#7` มืดสลัว (Rim Light จัด) | มุมเดิมเป๊ะ แต่เปิด Key Light ด้านหน้าสว่างเต็มตัว | แสงสตูดิโอกวาดเปิดหน้าหุ่นทั้งที่หุ่นแข็ง 100% |
| **2. Controlled `60°–90°` Turntable Orbit** | หน้าซ้าย 3/4 (เช่น `S06`) | หน้าขวา 3/4 (`Nano Banana 3` ไม่ mirror) | กล้องหมุนรอบโต๊ะหมุนเนียนๆ โชว์สกัลป์ครบด้าน |
| **3. `90°` Flat-Lay → `35°` Tilt-Down** | `#3` มุมนกตรงดิ่ง `90°` | มุมเอียง `35°` เหนือหุ่นตัวเดียวกัน | เปิดแบบกระดานยุทธวิธีแล้วดิ่งเข้าสู่สนามรบ |
| **4. Crane-Down `TE01` High-Ground Reveal** | มองจากด้านบนเสา `TE01` | ระดับสายตาหน้าหุ่นบนยอดเสา `TE01` | โชว์ความได้เปรียบ High Ground ชัดเจน |
| **5. Desk-to-Battlefield Match-Cut** ⭐ | `#12` หุ่นบนแผ่นรองตัด/โต๊ะฮอบบี้ | `#8` ตำแหน่งเดิมเป๊ะ เปลี่ยนฉากเป็น `GM02` Split-Gel | หุ่นล็อกนิ่งกลางจอ แต่โต๊ะแปลงเป็นสนามรบอวกาศ |
| **6. Rigid Chess-Piece Hex-to-Hex Slide** | หุ่นอยู่ Hex A | หุ่นฐานเดิมเป๊ะ ย้ายไป Hex B | โชว์สกิล Dash / Pull 1 ช่องโดยไม่ขยับขา |

> **กฎทอง Twin-Frame:** สร้าง `End Frame` ด้วยการเอา `Start Frame` มาแก้ไขผ่าน `Nano Banana 3` (`0 cr`) เท่านั้น — เปลี่ยน **แค่แสง / มุมกล้อง / ฉากหลัง** โดยรักษาศูนย์กลางและขนาดหุ่นใน Band 2 ให้ใกล้เคียงเดิมเพื่อลด morphing กลางคลิป

### Tier 4 — Tactile Real-Prop Interactions (`4s–8s` = `12–24 cr` หรือ `$0` คลิปมือถือจริง)

- **Toss-In & Full-Stop `D10` Dice Roll:** Start Frame ต้องเป็น **แมทว่าง** (ห้ามมีเต๋านอนรออยู่ก่อน) → โยนเต๋า `20 mm` สีดำเข้ามาเด้งแล้ว **หยุดสนิทบนแมท** (ห้าม `ping-pong` ย้อนกลับ! ใช้ hold/slow ท้ายคลิปแทน)
- **Fingertip Pinch & Slide Base:** ปลายนิ้วจับขอบฐาน `48×42 mm` เลื่อนข้าม 2 ช่อง Hex เหมือนหมากรุก
- **Token Drop / Stack:** มือวางโทเค็น `TO01` Energy / Damage ข้างฐานจังหวะพูดตัวเลข *(ต้องตรวจ **5 เฟรม `0/25/50/75/100%`** ทุกครั้ง!)*

### Tier 5 — Scene-to-Scene Editing Transitions & Pacing Rhythm (`35–46s`)

1. **Scale Match-Cut (`Full → 100mm Macro`):** จบ `S01` (`#1` Worm's-Eye เต็มตัว) ตัดฉับเข้า `S02` (`#2` Macro `100mm`) ด้วยทิศทางซูมต่อเนื่อง + SFX Whoosh เบาๆ (`-16 dB`)
2. **Directional Whip-Pan Blur Cut (`6–8f`):** แพน/เบลอทิศเดียวกันรอยต่อ `S02 → S03` หรือ `S04 → S05` (ทำ `$0` ใน FFmpeg ได้)
3. **Silhouette-to-Lit Beat Cut:** เปิด Frame 0 แสงสลัว (`#7`) → จังหวะพูด *"S-TIER"* / ชื่อหุ่น ตัดเข้า `#8` Split-Gel สว่างตรงบีต
4. **Speed-Ramp Beat Sync (`1.5× → 0.5×`):** เร่งสปีดช่วงกล้องเข้าหาหุ่น แล้วผ่อนสโลว์ตรงใบหน้า/อาวุธ
5. **UI / Card Motion Sync (`render_reel.py`):** ผสาน Card Spotlight Tuck (`10f ease-out`) + Band 3 `soft_typewriter` (`120 ms`) + `SubClimax` (`1–2` คำพีคต่อ EP)

---

## 6. ตารางจับคู่มาตรฐาน: Keyframe (`01`–`08`) × Video Movement × งบเครดิต

| Keyframe Sample | Movement แนะนำอันดับ 1 | ตัวเลือกรอง | Pose-Lock | งบแนะนำ |
| :--- | :--- | :--- | :---: | :---: |
| **`01` Worm's-Eye + Dutch (`#1`+`#6`)** | Probe-Lens Glide + Tilt-Up (Tier 2) | FFmpeg `zoom_in_slow` (Tier 1) | 🟢 สูงมาก | `$0` KB / `12 cr` |
| **`02` Extreme Macro `100mm` (`#2`)** | Rack-Focus Pull (Tier 2) | Lateral Macro Drift (Tier 1) | 🟢 สูง | `$0` KB / `12 cr` |
| **`03` True `90°` Flat-Lay (`#3`)** | `90° → 35°` Twin-Frame Tilt-Down (Tier 3) | Slow Zoom-Out (Tier 1) | 🟢 สูงสุด | `$0` KB / `12 cr` |
| **`04` Peek-Through + `TE01` (`#4`+`#5`)** | Foreground-Occlusion Parallax Slide (Tier 2) | Crane-Down High-Ground (Tier 3) | 🟡 ปานกลาง | `12 cr` |
| **`05` Backlit Rim (`#7`)** | Backlit Haze & Rim Shimmer (Tier 2) | **Lighting-Shift Reveal** (Tier 3) | 🟢 สูงมาก | `12–18 cr` |
| **`06` Split-Gel Hangar (`#8`+`#9`)** | Desk-to-Battlefield Match-Cut / Turntable (Tier 3) | Focus-Snap + Slow Push (Tier 1) | 🟢 สูงมาก | `$0` KB / `12–18 cr` |
| **`07` Fingertip Scale (`#10`)** | FFmpeg Slow Push-In (Tier 1 — นิ้วไม่เพี้ยน) | ถ่ายมือถือจริง 3 วิ | 🟡 ปานกลาง | **`$0`** |
| **`08` Card Stand + Desk POV (`#11`+`#12`)** | Slow Lateral Parallax + Rack-Focus การ์ด (Tier 2) | ถ่ายโต๊ะจริง + D10 roll (Tier 4) | 🟡 ปานกลาง | `12–24 cr` |

---

## 7. สูตรสลับมุม & Movement 6 ซีนไม่ให้ซ้ำ (EP05+ Blueprint · งบ `36–48 cr/EP`)

| ซีน | หน้าที่ | Keyframe (ไม่ซ้ำระยะ/ความสูงติดกัน) | Video Movement + Transition | งบ |
| :---: | :--- | :--- | :--- | :---: |
| **`S01`** | Hook `0–4s` | **`#7`** Backlit Rim *(หรือ `#1`+`#6` Worm's-Eye)* | *Lighting-Shift Reveal* (`Start→End` `4s`) *หรือ* KB `$0` | `$0–12 cr` |
| **`S02`** | Stats & อาวุธ | **`#2`** Extreme Macro `100mm` *(หรือ `#3` Flat-Lay)* | *Scale Match-Cut* → *Rack-Focus / Lateral Drift* (`4s`) | `$0–12 cr` |
| **`S03`** | สกิล + ข้อควรระวัง | **`#4`+`#5`** Peek-Through **`TE01`** แท้ | *Whip-Pan Cut* → *Parallax Slide* (`4s`) | `12 cr` |
| **`S04`** | การ์ดคู่ใจ | **`#9`** Hangar Beam Slash *(หรือ `#3` Flat-Lay)* | *Slow Zoom + Card Tuck `10f`* | **`$0`** |
| **`S05`** | ทีม 3 ตัว | **`#12`** Opponent POV *(หรือ Reuse ทีมที่ผ่าน QA)* | Reuse `$0` *หรือ* Toss-In `D10` (`4–6s`) | `$0–18 cr` |
| **`S06`** | Verdict + Save CTA | **`#8`** Split-Gel *(หรือ `#7` / `#11` Card Stand)* | *`60°` Studio Turntable* (`4s`) + *Impact Micro-Shake* | `12 cr` |
