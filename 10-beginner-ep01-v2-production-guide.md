# Production Guide — Beginner EP 01 · V2 (Remaster): "สายต่อกันพลาเคยเป็นปะ? ลองเปิดใจให้ Gundam Assemble"

> **Creative Style:** Authentic Thai **"เพื่อนป้ายยาแบบจริงใจ"** (*Honest Hobby Friend* — zero ad-brochure vibe!).  
> **Gate 2 Review Board:** [ep01-v2-storyline-review.html](file:///c:/Time/Project/Gundam%20Assemble/canva/Gundam%20Assemble/EP01/ep01-v2-storyline-review.html)  
> **Storyline JSON:** [ep01-v2-storyline.json](file:///c:/Time/Project/Gundam%20Assemble/canva/Gundam%20Assemble/EP01/ep01-v2-storyline.json)

- **Target Runtime:** `~43 seconds` (`1080×1920`, `30 fps`, full-bleed `9:16`)
- **Voice & Pacing:** `th-TH-NiwatNeural` at `+6%` natural conversational pace (`silencedetect`-synced, `-15 LUFS` VO over `-21 dB` warm lo-fi underscore + `50–150 ms` micro-SFX)
- **Visual & Caption Architecture (`$0` Local Hybrid):** Full-bleed `9:16` footage (zero letterboxed 4:3 frames) + borderless **Band 1** Edge-headless PNG headlines (`Y: 292–460 px`, `X: 85–875 px`, `Kanit ExtraBold`) + **Band 2** clear miniature stage (`Y: 470–1080 px`) + **Band 3** animated `libass` Thai captions (`soft_typewriter` + `SubBox` pill at `pos(480, 1215)`, `#F5B841` gold sweep, `80/20` `SubClimax` on `S04` & `S05` only).

---

## 0. What Changed from V1 → V2 (QA Remaster Fixes)

| V1 Blocker / Gap | V2 Remaster Fix |
| :--- | :--- |
| Leaked draft labels (`EP01 (OPTION A)`, `SCENE 3 HONEST FLAWS`) & mismatched timestamps baked into top danger zone (`Y < 290`) | **Removed all internal labels/timestamps.** All Band 1 headlines sit strictly inside `Y: 290–465 px`, `X: 80–880 px`. |
| Fake AI-hallucinated box (`"MECHA ASSAULT WARFRONT"`), wrong sculpts (`Barbatos` holding a mace, grounded `Char's Zaku II`, standing `RX-78-2`), flat heights, and spotted `D6` die | **100% Bandai-grounded sculpts & mm scale:** Uses official [`ST01-box-cover-and-board.jpg`](file:///c:/Time/Project/Gundam%20Assemble/assets/miniature-references/ST01/ST01-box-cover-and-board.jpg), [`GM01`](file:///c:/Time/Project/Gundam%20Assemble/assets/miniature-references/accessories/GM01/GM01-tabletop-setup-example.jpg), [`TE01`](file:///c:/Time/Project/Gundam%20Assemble/assets/miniature-references/accessories/TE01/TE01-tabletop-setup-with-st01.jpg), real `48×42 mm` hex bases, `20 mm` **D10 dice**, and verified height spread (`65 mm` to `111 mm`). |
| Letterboxed `4:3` Canva PNG slides with `50%` black dead space & `zoompan` zooming the text/HUD frames | **Full-bleed `9:16` footage** with `Band 1` & `Band 3` overlays composited separately so motion never zooms text/borders. |
| Bottom callouts colliding into TikTok/IG/YT UI (`Y > 1330`, `X > 880`) + raw OS emojis (`👇👇`) baked into PNG | **Strict Cross-Platform Safe Zones** (`X: 80–880`, `Band 3 <= 1330`) and **zero raw OS emojis** inside rendered PNG/ASS overlays. |
| Static text slabs held for `8.66–10.78s` with zero caption animation | **Animated `libass` Band 3 captions** (`soft_typewriter` `120 ms` + `SubBox` pill + 2 `SubClimax` punch beats on `S04`/`S05`) + `Whoosh`/`Dice`/`Impact` micro-SFX. |

---

## 1. 3-Layer Hook Options (0–3 Seconds)

### Primary Hook (Locked in Draft — *Relatable Gunpla Pain Point*)
- **Visual (Frame `0.00s`, `0 ms` fade):** An actual assembled `1/100 Master Grade (MG) RX-78-2 Gundam` Gunpla (`~180 mm` tall, panel-lined) standing quietly on a glass/wood display shelf with subtle dust catching soft window light alongside other shelf-queen Gunpla. **ZERO Gundam Assemble miniatures, ZERO game box, ZERO logos in `0–3s`.**
- **Verbal:** *"สายต่อกันพลาเคยเป็นปะ… ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย"*
- **On-Screen Text (Band 1):** `สายต่อกันพลาเคยเป็นปะ?` (`เคยเป็นปะ?` in `#F5B841` gold) + sub `ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ`

### Alternate Hooks (Optional A/B Variants If You Want to Swap `S01`)
1. **Outsider Curiosity (*"กาชาปองหรือบอร์ดเกม?"*):**
   - **Visual:** `ST01-U01` RX-78-2 (`69 mm`) sitting next to a `26 mm` Thai 10-Baht coin on a hobby cutting mat, shelf behind.
   - **Verbal:** *"เห็นหุ่นจิ๋วสูงห้าหกเซนแบบนี้ ไม่ใช่กาชาปองนะครับ — แต่มันคือบอร์ดเกมกันพลาจาก Bandai ที่เอาลงกระดานสู้กันได้จริง!"*
   - **On-Screen Text:** `ไม่ใช่กาชาปอง… แต่มันเล่นสู้กันได้!`
2. **Cost / Skeptic Confession (*"หุ่นจิ๋ว + ฉากกระดาษ แต่ดันติดใจ"*):**
   - **Visual:** Unpainted grey `ST01-U01` sprue/mini next to cardboard terrain, then quick cut to painted board.
   - **Verbal:** *"ตอนแรกเกือบไม่ซื้อ Gundam Assemble เพราะหุ่นจิ๋วแถมฉากกระดาษ… แต่พอตั้งกระดานทอยเต๋าเล่นจริง ดันติดใจเฉย!"*
   - **On-Screen Text:** `เกือบไม่ซื้อ… เพราะหุ่นจิ๋วกับฉากกระดาษ!`

---

## 2. Scene-by-Scene Blueprint (`~43s` Total)

**Global Overlay Rules:**
- **Band 1 (`Y: 292–460 px`, `X: 85–875 px`):** Borderless white `Kanit ExtraBold` (`58–64 px`) with `#F5B841` gold accent + `Prompt SemiBold` sub (`32–34 px`), heavy dark drop shadow (`0 4px 18px rgba(0,0,0,0.88)`). **Frame `0.00s` instant (`0 ms`) on `S01`; `150–200 ms` slide-up on `S02–S06`.**
- **Band 2 (`Y: 470–1080 px`):** **100% clear** over miniatures, hands, and D10 dice.
- **Band 3 (`pos(480, 1215)`, `X: 85–875 px`):** `libass` `soft_typewriter` (`chunk_fade_ms: 120`, `SubBox` `58 px`, `#F5B841` gold active chunk, `<= 2` lines, `3–6` Thai words/line). Reserve `SubClimax` (`76 px` `Kanit ExtraBold`) strictly for **2 peak beats**: `S04` (`มันส์กว่าที่คิดเยอะ!`) and `S05` (`งบแค่พันต้นๆ!`).

| Scene | Time | Beat & Cast (`unit_id` + mm Scale) | Spoken Thai VO (`vo_thai` / `vo_phonetic`) | Band 1 Headline (Borderless) | Band 3 `libass` Caption Beats | Visuals, Props & Rigid-Statue Camera Plan |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **`S01`** | `0:00–0:05` | **Relatable Pain Point**<br>**Cast:** `0` minis (Actual `1/100 MG RX-78-2` Gunpla prop) | **VO:** `สายต่อกันพลาเคยเป็นปะ… ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย`<br>**TTS:** Same | **สายต่อกันพลา`เคยเป็นปะ?`**<br>`ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ` | `0.00s` (`frame0`, instant): `สายต่อกันพลา` / `เคยเป็นปะ…`<br>`2.10s`: `ต่อเสร็จสวยๆ` / `ก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย` | Actual assembled `1/100 MG RX-78-2` Gunpla (`~180 mm`, panel-lined) standing untouched on a dusty glass/wood display shelf beside other shelf-queen Gunpla. **Zero miniatures, zero box/logos.** Slow macro dolly pan with shallow depth of field. |
| **`S02`** | `0:05–0:10` | **Honest Reveal**<br>**Cast:** Solo `ST01-U01` RX-78-2 (`69 mm`, hero) | **VO:** `จนผมไปลองจัดกล่องนี้มาครับ — Gundam Assemble บอร์ดเกมกันพลาตัวจิ๋วจาก Bandai ที่เอาหุ่นมาลงกระดานสู้กันได้จริง`<br>**TTS:** `...กันดั้ม แอสเซมเบิล บอร์ดเกมกันพลาตัวจิ๋วจากบันได...` | **จนลองเปิดใจให้ `Gundam Assemble`**<br>`บอร์ดเกมกันพลาจิ๋วจาก Bandai · กล่อง ST01` | `5.15s`: `จนลองจัดกล่องนี้มา` / `Gundam Assemble จาก Bandai`<br>`7.90s`: `เอาหุ่นตัวจิ๋ว` / `ลงกระดานสู้กันได้จริง` | `ST01-U01` (`69 mm`) placed onto official `GM01` hex map (`~54 mm` hexes) with real official [`ST01` box](file:///c:/Time/Project/Gundam%20Assemble/assets/miniature-references/ST01/ST01-box-cover-and-board.jpg) angled in background bokeh + `TO01` tokens & `20 mm` D10 dice. Slow macro push-in + subtle `80 ms` `Whoosh`. |
| **`S03`** | `0:10–0:18` | **Honest Flaws (*ติเพื่อให้อวยเนียน*)**<br>**Cast:** Solo `ST01-U01` RX-78-2 (`69 mm` unpainted grey, hero) | **VO:** `เอาจริงตอนแรกก็แอบลังเลนะ หุ่นมันจิ๋วประมาณ 5 ซม. ฉากในกล่องก็เป็นกระดาษ แถมแกะมาเป็นพลาสติกสีเทา ต้องมาตัดเส้นหรือทำสีเอง`<br>**TTS:** `...ประมาณห้าเซน...` | **บอกกันตรงๆ `ตอนแรกก็ลังเล`**<br>`หุ่นจิ๋ว ~5 ซม. · ฉากกระดาษ · พลาสติกเทา` | `10.15s`: `เอาจริงตอนแรกก็ลังเลนะ` / `หุ่นมันจิ๋วประมาณ 5 ซม.`<br>`13.20s`: `ฉากในกล่องเป็นกระดาษ` / `แถมเป็นพลาสติกสีเทา`<br>`15.70s`: `ต้องมาตัดเส้น` / `หรือทำสีเอง` | Green cutting mat macro: unpainted grey `ST01-U01` (exact leaping Beam Saber sculpt like [`ST01-group-unpainted.jpg`](file:///c:/Time/Project/Gundam%20Assemble/assets/miniature-references/ST01/ST01-group-unpainted.jpg)) beside `26 mm` Thai 10-Baht coin, cardboard hex terrain tile, and nippers/runner. Gentle 15° horizontal pan; zero limb movement. |
| **`S04`** | `0:18–0:26` | **The Turn + Easy Hex & D10**<br>**Cast:** `ST01-U01` (`69 mm`, hero) + `ST01-U04` Char's Zaku II (`65 mm`, rival) | **VO:** `แต่พอลองไปเล่น เอา RX-78-2 มาดวลกับ Char's Zaku II จริงๆ เออ… มันส์กว่าที่คิดเยอะ! ฟีลเหมือน Warhammer ย่อส่วน แต่ไม่ต้องวัดตลับเมตร เดินตามช่องหกเหลี่ยม แล้วทอยเต๋า D10 สู้กันเลย`<br>**TTS:** `แต่พอลองไปเล่น เอาอาร์เอ็กซ์เจ็ดแปด... แซ็คชาร์... วอร์แฮมเมอร์... เต๋าดีสิบ...` | **แต่พอลองไปเล่น… `มันส์กว่าที่คิด!`**<br>`เหมือน Warhammer ย่อส่วน แต่ไม่ต้องวัดตลับเมตร` | `18.15s`: `แต่พอลองไปเล่น` / `เอา RX-78-2 ดวล Char's Zaku II`<br>`20.50s` (**`SubClimax #1`**, `pop`): `มันส์กว่าที่คิดเยอะ!`<br>`22.10s`: `เหมือน Warhammer ย่อส่วน` / `เดินช่อง 6 เหลี่ยม ทอย D10` | Overhead `GM01` hex board + `TE01` terrain: `ST01-U01` (`69 mm`) facing `ST01-U04` (`65 mm`, flight peg + Bazooka). Adult fingertips pinch Char's Zaku II's black hex base and slide it rigidly like a chess piece while two `20 mm` **D10 dice** tumble onto mat. Crisp dice-clatter SFX (`-14 dB`). |
| **`S05`** | `0:26–0:35` | **Thai Baht Value + 6-Unit Scale Lineup**<br>**Cast:** `ST01-U01` (`69 mm`, hero) + `ST01-U02` (`67 mm`, teammate) + `ST01-U03` (`79 mm`, teammate) + `ST01-U04` (`65 mm`, rival) + `ST01-U05` (`111 mm`, rival) + `ST01-U06` (`93 mm`, rival) | **VO:** `แถมงบแค่พันต้นๆ กล่อง ST01 ได้หุ่นครบ 6 ตัว ทั้ง RX-78-2, Wing Zero, Barbatos ยัน Char's Zaku II, Epyon แล้วก็ Vidar เล่นได้ 2 คนครบเลย`<br>**TTS:** `...เอสทีศูนย์หนึ่ง... อาร์เอ็กซ์เจ็ดแปด วิงซีโร่ บาร์บาทอส ยันแซ็คชาร์ เอเปี้ยน แล้วก็วิดาร์...` | **`งบพันต้นๆ` ได้ครบ 6 หุ่น เล่น 2 คน!**<br>`กล่องเดียว Starter Set 01 (ST01) ครบพร้อมเล่น` | `26.15s` (**`SubClimax #2`**, `pop`): `งบแค่พันต้นๆ!`<br>`27.80s`: `ST01 ได้หุ่นครบ 6 ตัว` / `RX-78-2 · Wing Zero · Barbatos`<br>`31.30s`: `Char's Zaku II · Epyon · Vidar` / `เล่นได้ 2 คนครบเลย` | Wide 3v3 face-off on `GM01` + `20 mm` D10 dice + fanned `63×88 mm` Tactics cards. **True height spread:** Left = `Wing Zero EW` (`67 mm`, `77 mm` wide wingspan), `RX-78-2` (`69 mm`), `Barbatos` (`79 mm` Tail Blade, crouched, NO mace). Right = `Char's Zaku II` (`65 mm`), `Vidar` (`93 mm` high peg), `Epyon EW` (`111 mm` towering green Beam Sword — `~1.7×` taller than Zaku!). Slow crane-down pull-back. |
| **`S06`** | `0:35–0:43` | **Soft Friend Close & Beginner CTA**<br>**Cast:** Solo `ST01-U01` RX-78-2 (`69 mm`, hero) | **VO:** `ใครสายต่อหุ่นแต่อยากลองเอาหุ่นมาสู้กันจริงๆ ผมว่าอันนี้เริ่มง่ายสุดละ — เล่นยากไหม หรือไม่ทำสีเล่นได้หรือเปล่า เมนต์ถามไว้เลย เดี๋ยวทำคลิปตอบให้ครับ`<br>**TTS:** Same | **สายต่อหุ่น `เริ่มอันนี้ง่ายสุดละ!`**<br>`อยากรู้เรื่องไหน เมนต์ถามไว้ได้เลย` | `35.15s`: `ใครสายต่อหุ่น` / `อยากลองเอาหุ่นมาสู้กันจริง`<br>`37.60s`: `อันนี้เริ่มง่ายสุดละ` / `เล่นยากไหม · ไม่ทำสีได้เปล่า?`<br>`40.30s`: `เมนต์ถามไว้เลย` / `เดี๋ยวทำคลิปตอบให้ครับ` | Dramatic warm desk portrait: solo painted `ST01-U01` RX-78-2 (`69 mm` on `48×42 mm` black hex base) dead-center on dark hex mat with `20 mm` D10 dice & warm bokeh. Slow macro push-in; hard cut `0.25s` after final word. **Zero raw emojis.** |

---

## 3. Native 4-Platform SEO Captions, Hashtags & Pinned Comments

> Following `viral-captions-and-ctas`: **1 clear CTA per platform** (no engagement-bait phrasing like *"กดไลก์กดแชร์"* or *"คอมเมนต์คำว่า..."*), **3–5 niche hashtags**, and an **objection-killer pinned comment**.

### TikTok (Attach `ST01` Yellow Basket quietly)
```text
สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ… จนมาเจอ Gundam Assemble 🤖🎲

เอาจริงตอนแรกก็ลังเลเพราะหุ่นจิ๋ว ~5 ซม. แถมฉากเป็นกระดาษและเป็นพลาสติกเทาต้องทำสีเอง แต่พอลองไปเล่นทอยเต๋า D10 กับเพื่อนจริงๆ คือเพลินมาก ฟีลเหมือน Warhammer ย่อส่วนที่ไม่ต้องวัดตลับเมตร กล่อง ST01 งบพันต้นๆ ได้ครบ 6 หุ่น เล่นได้ 2 คนเลย

ใครกำลังเล็งๆ อยู่แล้วสงสัยเรื่องไหน (เล่นยากไหม / ไม่ทำสีเล่นได้เปล่า / กล่องไหนแท้) พิมพ์ถามไว้ในคอมเมนต์ได้เลยครับ เดี๋ยวทำคลิปเล่าให้ฟัง 👇

#GundamAssemble #กันดั้มแอสเซมเบิล #กันพลา #บอร์ดเกม
```
**Pinned Comment (Objection-Killer):**
> `คำเตือนก่อนกดสั่ง: ระวังสับสนกับกล่อง "Gundam Card Game" นะครับ ชื่อและรูปหน้ากล่องคล้ายกันมากแต่คนละเกม 😅 ถ้าอยากเล่นบอร์ดเกมหุ่นจิ๋ว ให้เช็กคำว่า "Gundam Assemble Starter Set 01 [ST01]" บนหน้ากล่องครับ (เดี๋ยวคลิปหน้าเทียบให้ดูชัดๆ!)`

### Shopee Video (Soft orange tag for `ST01`)
```text
สายต่อกันพลาที่อยากเอาหุ่นมาสู้กันจริง ลองดู Gundam Assemble กล่อง Starter Set 01 [ST01] ครับ 🤖🎲

หุ่นจิ๋วสเกล ~1/360 ต่อแบบกันพลาไม่ต้องใช้กาว ลงกระดาน 6 เหลี่ยมทอยเต๋า D10 สู้กันได้เลย งบพันต้นๆ ได้ครบ 6 ตัว (RX-78-2, Wing Zero EW, Barbatos, Char's Zaku II, Epyon EW, Vidar) เล่นได้ 2 คนพร้อมบอร์ดและลูกเต๋า (เช็กพิกัดกล่องแท้ได้ที่แท็กด้านล่าง ระวังกดผิดเป็นกล่องการ์ดเกมนะ!)

#GundamAssemble #กันพลา #บอร์ดเกม #ShopeeVideo
```

### Instagram Reels (First line lands before ~125-char cutoff; save/send angle)
```text
สายต่อกันพลาเคยเป็นปะ… ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะไม่เคยจับอีกเลย 😅

จนได้ลอง Gundam Assemble กล่อง ST01 งบพันต้นๆ — ตอนแรกลังเลเรื่องหุ่นจิ๋ว ~5 ซม. กับฉากกระดาษ แต่พอเอาลงกระดาน 6 เหลี่ยมทอยเต๋า D10 สู้กันจริงคือสนุกเกินคาด เซฟเก็บไว้ดูหรือส่งให้เพื่อนสายต่อหุ่นที่อยากหาเกมตั้งวงเล่นด้วยกันได้เลย

สงสัยตรงไหน (กฎยากไหม / มือใหม่ไม่ทำสีเล่นได้เปล่า) ถามไว้ในคอมเมนต์ เดี๋ยวทำคลิปตอบให้ครับ 👇

#GundamAssemble #GunplaThailand #บอร์ดเกม #TabletopTH
```

### YouTube Shorts (SEO Title + Description + Pinned Comment)
- **Title:** `สายต่อกันพลาเคยเป็นปะ? ลองเปิดใจให้ Gundam Assemble บอร์ดเกมกันพลาจิ๋ว [ST01] #Shorts`
- **Description (first 125 chars carry primary keywords):**
  ```text
  รีวิว Gundam Assemble Starter Set 01 (ST01) สำหรับสายต่อกันพลา — หุ่นจิ๋ว ~5 ซม. ฉากกระดาษ พลาสติกเทา เล่นสนุกจริงไหม คุ้มงบพันต้นๆ หรือเปล่า?

  ได้ครบ 6 หุ่น (RX-78-2, Wing Zero EW, Barbatos Lupus Rex, Char's Zaku II, Gundam Epyon EW, Gundam Vidar) พร้อมกระดาน 6 เหลี่ยม เต๋า D10 และการ์ด Tactics เล่นได้ 2 คน

  #GundamAssemble #กันพลา #บอร์ดเกม #Shorts
  ```
- **Pinned Comment:**
  ```text
  ใครกำลังเล็ง Gundam Assemble แต่อยากรู้เรื่องไหน (เล่นยากไหม / ไม่ทำสีเล่นได้เปล่า / ระวังซื้อผิดกล่องการ์ดเกม) คอมเมนต์ถามไว้ได้เลยครับ เดี๋ยวทยอยทำคลิปสั้นตอบให้ทีละเรื่อง!
  ```
