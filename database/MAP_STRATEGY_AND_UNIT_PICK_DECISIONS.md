# Gundam Assemble — Map-by-Map Strategy & Unit Pick Decision Playbook (All 5 Official 3v3 Maps)

> **Last Verified:** December 29, 2026
> **Primary Official Sources:** Official Bandai Scenario PDFs (`ST01 Scenario 1`, `ST01 Scenario 2`, `DX01 Scenario 3`, `DX01 Scenario 4`, `OP01 Scenario 1`), Challenger Cup Tournament Format (`v1.0`/`v1.1`), Friendly Battle Event Format (`v1.1`), and `alphaside.tech` competitive meta notes.
> **Companion Docs:** [`CHALLENGER_CUP_COMPETITIVE_RULES.md`](CHALLENGER_CUP_COMPETITIVE_RULES.md) · [`COMPETITIVE_STRATEGY_AND_DECKBUILDING_GUIDE.md`](COMPETITIVE_STRATEGY_AND_DECKBUILDING_GUIDE.md)

คู่มือฉบับเต็มสำหรับ **การวางแผนรายแผนที่ (Map-by-Map Strategy)** และ **ระบบตัดสินใจเลือกหุ่นเข้าทีม (`Unit Pick & 4→3 Sideboard Decision Framework`)** ครอบคลุมทั้ง **3 แผนที่แข่งจริง Challenger Cup Vol. 1** และ **2 แผนที่หมุนเวียน Friendly Battle** เพื่อให้ทีมคอนเทนต์ `@tk.tabletop` หยิบไปทำคลิปวิเคราะห์กลยุทธ์ระดับโปรได้ทันที

---

## 1. Quick-Comparison Matrix: All 5 Official 3v3 Maps

| Map Name | Code | Official Event Pool | Objectives & VP Scoring | Key Map Gimmick / Terrain | Top Winning Archetype |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Operation Sleeping Leviathan** | `ST01 Sc. 1` | **Challenger Cup** *(Swiss + **Top 8**)*<br>Friendly Battle *(Default)* | **4 Obj** (`2` กลางป้อม = `5 VP`, `2` ปีกซ้าย/ขวา = **`8 VP`**) · `7` Garrisons/ฝั่ง | เนิน `Height 0/1/2` ป้อมกลาง | **Flank Mobility & High-Ground Control** |
| **Operation Lockdown** | `DX01 Sc. 3` | **Challenger Cup** *(Swiss + **Top 4**)*<br>Friendly Battle *(Rotation)* | **4 Obj** (`1` กลางเมือง = **`8 VP`**, `3` รอบนอก = `5 VP`) · `7` Garrisons/ฝั่ง | **9 Impassable Terrain** (ซอยตัน/ทางแคบ) | **Terrain-Bypass Teleport / LoS-Ignore / Corridor Mines** |
| **Operation Shattered Vortex** | `OP01 Sc. 1` | **Challenger Cup** *(Swiss + **Final**)*<br>Friendly Battle *(Rotation)* | **5 Obj** (`1` กลาง + `4` นอก = `5 VP` ทุกจุด) + **4 Nodes = `+8 VP`** + **Data Cores** (`+3/+6/+10 VP`) · `2` Bases/ฝั่ง | **Instant Flip** (แย่งยึดทันทีไม่รีเซ็ตกลาง) + **4 Singularity Pulses** (จบเกมระเบิด **`6 dmg`**!) | **High-HP Center Anchor + Late-TL Flippers** |
| **Operation Azure Fang** | `ST01 Sc. 2` | Friendly Battle *(Rotation)*<br>*(ไม่อยู่ใน Challenger Cup Vol.1)* | **4 Supply Crates** (`5 VP`/กล่อง เมื่อถือจบ Phase) · **`8` Garrisons/ฝั่ง** (`32 VP`!) | **จบ Action บนจุด = หยิบกล่องเดินหนีได้** · **Dash / Push / Pull = ทำกล่องหล่นทันที!** | **Push/Pull Thieves + High-Advance Carriers** |
| **Operation Gravedigger** | `DX01 Sc. 4` | Friendly Battle *(Rotation)*<br>*(ไม่อยู่ใน Challenger Cup Vol.1)* | **3 Obj เท่านั้น!** (`1` กลาง Minovsky = `5 VP`, `2` ขอบซ้าย/ขวา = **`8 VP`**) · `7` Garrisons/ฝั่ง | **6 Impassable Terrain** + **2 Fusion Charge Caches** (วางระเบิด `1 dmg + Fracture` อัตโนมัติ!) | **Fracture Cash-In (`Epyon`) + Non-Combat Aura (`Zeong`) + Push/Pull Traps** |

---

## 2. เจาะลึก 3 แผนที่แข่งจริง Challenger Cup Vol. 1

---

### MAP 1: Operation Sleeping Leviathan (`ST01 Scenario 1` — Swiss & **Top 8**)

#### ข้อมูลแผนที่และคณิตศาสตร์แต้ม
- **Components:** `1` Base/ฝั่ง · `7` Garrisons/ฝั่ง (`28 VP` บนกระดาน) · `9` Upgrades · `2` Energy · `4` Objectives.
- **VP Breakdown:**
  - `Obj 1 & 2` (ในป้อมกลาง): จุดละ **`5 VP`** (`10 VP/Phase`)
  - `Obj 3 & 4` (ปีกซ้ายและขวาด้านนอก): จุดละ **`8 VP`** (**`16 VP/Phase` = `32 VP` ใน 2 Phase!**)
- **Terrain:** มีความต่างระดับ `Height 0 / 1 / 2` ชัดเจน (Falling ตกจากที่สูงโดน `2` non-combat damage).

#### กลยุทธ์ชนะ (Phase-by-Phase Playbook)
- **กับดักมือใหม่ (Rookie Trap):** มือใหม่มักเอาหุ่น 3 ตัวไปตะลุมบอนกันตรงป้อมกลาง (`5 VP`) ปล่อยให้คู่แข่งส่งตัวเร็ววิ่งกวาดปีก `8 VP` + เก็บ Garrison ฟรีจนแต้มขาดตั้งแต่จบ Phase 1!
- **Phase 1 (Rounds 1–10) — "2-1 Overload Flank":**
  - ส่ง **Flanker 1 ตัว** (`Char's Zaku II` / `Delta Plus`) วิ่งกวาดปีก `8 VP` ฝั่งหนึ่งพร้อมเก็บ Garrison + Upgrade ระหว่างทาง.
  - ส่ง **Anchor + Carry 2 ตัว** คุมอีกฝั่งหนึ่ง (กึ่งกลาง + ปีก `8 VP` อีกด้าน) เพื่อกดดันให้คู่แข่งต้องเลือกทิ้งอย่างน้อย 1 ปีก `8 VP`.
  - ล็อกตำแหน่งยึด `8 VP` ในช่วง **`TL 8–10`** ให้เรามีเทิร์นเดินปิดท้ายก่อนจบ Phase.
- **Phase 2 (Rounds 1–10) — "Hold 1 Flank + Deny Opponent's 8 VP":**
  - เนื่องจาก Objective ยึดแล้วไม่ต้องยืนเฝ้า ให้ส่งตัวเร็วไปป่วนปีก `8 VP` ของคู่แข่ง (ใช้ `Claiming Vengeance` หรือ `Contest Ground` ขโมยท้าย Phase) และใช้ Push/Pull ผลักศัตรูตกจากป้อม `Height 2` เพื่อกิน Falling `2 dmg` ฟรี!

#### Unit Pick Decision — ควรหยิบใคร / ควรตัดใคร (`Sleeping Leviathan`)
| กลุ่มการตัดสินใจ | รายชื่อหุ่น (Mobile Suits) | เหตุผลเชิงกลยุทธ์ |
| :--- | :--- | :--- |
| **MUST PICK (เก่งพุ่งเป็น S+ บนแมพนี้)** | **`Char's Zaku II`** (`ST01-U04`)<br>**`Gundam Vidar`** (`ST01-U06`)<br>**`Delta Plus`** (`EX01-U03`)<br>**`Gundam [EMS]`** (`PA01-U01`) | • **Char:** Dash 6 ช่อง + Char Kick กวาดปีก `8 VP` และ Garrison เร็วที่สุดในเกม.<br>• **Vidar:** `TL 1` + แมพมี 4 Obj ทำให้เปิด `AV Type-E` ได้แทบทุกเทิร์น + `Claiming Vengeance` ขโมย `8 VP` จากระยะ 3.<br>• **Delta Plus:** ยืนที่สูงยิง Range 5 คุมเลนเปิด + `Full System Burn` บินข้ามป้อมแย่งปีกท้ายเฟส.<br>• **EMS:** `TL 1` + `Challenge` คุมโซนกลาง/ปีก + `Toss Away` ผลักตกเนินกิน Falling `2 dmg`. |
| **STRONG FLEX (หยิบเสริมตาม Matchup)** | **`Wing Gundam Zero (EW)`** (`ST01-U02`)<br>**`Gundam Aerial`** (`EX02-U01`)<br>**`Rick Dom`** (`DX01-U08`) | • **Wing Zero:** `Hover` เดินข้ามความต่างระดับป้อมกลางไม่เสียช่องเดิน.<br>• **Aerial / Rick Dom:** แข็งและคุมปีกได้ดีในงบ VP ต่ำ (`Rick Dom 6 VP`). |
| **AVOID / BENCH (ดรอปลงบนแมพนี้)** | **`PA01 Guntank`** / **`DX01 Guntank`**<br>**`DX01 Gundam`** (`TL 4`)<br>**`Torohachi`** (ถ้าไม่มีตัวแบก) | เดินช้า/เริ่ม `TL 3–4` ทำให้เข้าถึงปีก `8 VP` ช้าเกินไป โดนฝั่ง `TL 1–2` กวาด Upgrade + Garrison หมดก่อน. |

---

### MAP 2: Operation Lockdown (`DX01 Scenario 3` — Swiss & **Top 4**)

#### ข้อมูลแผนที่และคณิตศาสตร์แต้ม
- **Components:** `1` Base/ฝั่ง · `7` Garrisons/ฝั่ง (`28 VP`) · `9` Upgrades · `2` Energy · **`9` Impassable Terrain** · `4` Objectives.
- **VP Breakdown:**
  - `Obj 1` (ใจกลางเมือง): **`8 VP`** (**จุดยุทธศาสตร์หลักของแมพ!**)
  - `Obj 2, 3, 4` (รอบนอกเมือง): จุดละ **`5 VP`** (`15 VP/Phase`)
- **Terrain:** **9 ช่อง Impassable Terrain** บล็อกทั้งการเดินและบัง Line of Sight กลายเป็นตรอกซอกซอยและคอขวดแคบมาก!

#### กลยุทธ์ชนะ (Phase-by-Phase Playbook)
- **กับดักมือใหม่ (Rookie Trap):** เอาหุ่นระยะประชิดเดินเรียงแถวเข้าไปติดคอขวดกลางเมือง -> โดนกับดัก Space Mines / `Reactive Fire` / AoE กวาดยกแผง หรือยิงไม่เห็นเพราะติดกำแพง Impassable!
- **Phase 1 (Rounds 1–10) — "Own the Chokepoints & Center 8 VP":**
  - รีบส่ง **Tank (`Challenge`)** หรือ **Zone Controller** เข้าไปยึดปากทางสู่ `Obj 1 (8 VP)` พร้อมเก็บ Upgrade รอบกลาง.
  - หากเล่นสาย **Teleport (`Darilbalde`)** หรือ **Mine (`Zaku Minelayer`)** ให้วาง RWS / Space Mines ปิดทางเดินคอขวด 1 ช่องทันที บังคับให้ศัตรูต้องเดินอ้อมไกล 2–3 เทิร์น!
- **Phase 2 (Rounds 1–10) — "LoS-Ignore & Bypass Assassination":**
  - ใช้การ์ด/สกิลที่ **เมิน Impassable Terrain และเมิน LoS** (`Ísvara Assault`, `Through the Debris`, `Guntank 120mm`, `Wing Zero Hover`) ล้วงหลังบ้านฆ่าตัวแบกที่หลบหลังตึก หรือใช้ Push ผลักศัตรูหลุดจากระยะยึด `Obj 1 (8 VP)`!

#### Unit Pick Decision — ควรหยิบใคร / ควรตัดใคร (`Operation Lockdown`)
| กลุ่มการตัดสินใจ | รายชื่อหุ่น (Mobile Suits) | เหตุผลเชิงกลยุทธ์ |
| :--- | :--- | :--- |
| **MUST PICK (เก่งพุ่งเป็น S+ บนแมพนี้)** | **`Darilbalde`** + **`Gundam Aerial`** (`EX02`)<br>**`Zaku Minelayer`** + **`Zeong`** (`DX01`)<br>**`Gundam [EMS]`** (`PA01-U01`)<br>**`DX01 Guncannon`** (`DX01-U02`) | • **Aerial + Darilbalde:** `Bit Assault` + `Ísvara Assault` **วาร์ปข้ามกำแพง Impassable 9 ช่องได้ทั้งแมพ!** และ Aerial (`16 HP Challenge`) ยืนแช่กลางเมือง `8 VP` โหดมาก.<br>• **Zaku Minelayer + Zeong:** วาง Space Mine ดักคอขวดแคบ ศัตรูหลบไม่ได้ + Zeong บวกดาเมจระเบิดเป็น `3 dmg` + ใช้ `Through the Debris` ยิงทะลุกำแพง!<br>• **EMS:** `17 HP Challenge` คุม `8 VP` กลางเมืองดีที่สุด.<br>• **DX01 Guncannon:** `Reactive Fire` ยิงฟรี `2 dmg` ทุกครั้งที่ศัตรูเดินเข้าประชิดกลางเมือง + Push 2 ผลักหลุดจุด `8 VP`! |
| **STRONG FLEX (เก่งขึ้นมากบนแมพนี้)** | **`PA01 Guntank`** / **`DX01 Guntank`**<br>**`Wing Gundam Zero (EW)`** (`ST01-U02`)<br>**`Gundam Epyon (EW)`** (`ST01-U05`) | • **Guntank:** ยิง **Ignores LoS** ข้ามกำแพง Impassable ได้ตลอดเกม (`DX01 Guntank` มี `Dig In` ยึด Obj ทันที!).<br>• **Wing Zero / Epyon:** แมพแคบทำให้ศัตรูยืนกระจุก -> `Twin Buster Rifle` และ `War Edge` (5-hex wedge) โดน 2–3 ตัวง่ายขึ้นมาก! |
| **AVOID / BENCH (ดรอปลงบนแมพนี้)** | **`Delta Plus`** (`EX01-U03`)<br>**`Gundam Pharact`** (ถ้าไม่เล่นฟูล WFM)<br>**`Barbatos`** (ถ้าไม่มี `Ghost Step`) | กำแพง Impassable 9 ช่องตัดมุมยิง Range 5 ของ Delta Plus/Pharact และทำให้หุ่นวิ่งทางตรงติดคอขวด. |

---

### MAP 3: Operation Shattered Vortex (`OP01 Scenario 1` — Swiss & **FINAL [Top 2]**)

#### ข้อมูลแผนที่และคณิตศาสตร์แต้ม
- **Components:** **`2` Bases/ฝั่ง** · `7` Garrisons/ฝั่ง (`28 VP`) · **`10` Upgrades** · `2` Energy · **`5` Objectives** (`Obj 1` Central Singularity + `Obj 2–5` Outer Stabilization Nodes).
- **VP Breakdown & 3 กฎโหดเฉพาะแมพ:**
  1. **ทุก Objective = `5 VP`/Phase** (รวม `25 VP/Phase`) และมีกฎ **INSTANT FLIP** — ชนะ Contest จุดที่คู่แข่งยึดอยู่ **ยึดเป็นของเราทันทีไม่ต้องรีเซ็ตเป็น Neutral!**
  2. **4 Stabilization Nodes Bonus:** ยึดจุดนอกครบทั้ง 4 จุดพร้อมกัน -> ได้ **`+8 VP` ทันที** + **กันเอฟเฟกต์ Singularity Pulse รอบถัดไป** *(ทำได้ฝั่งละ 1 ครั้ง/เกม)*.
  3. **Data Cores + 4 Singularity Pulses (จบ Round 5 และ Round 10 ของทั้ง 2 Phase):** คนที่คุมจุดกลาง (`Obj 1`) ตอนจบ Round 5/10 จะได้ **1 Data Core** (`2 = +3 VP`, `3 = +6 VP`, `4 = +10 VP`) และเป็นคน **เลือกเอฟเฟกต์ Pulse**:
     - **Pulse 1 (P1 R5):** ทุกตัว `+1 Speed` หรือ `-1 Speed`
     - **Pulse 2 (P1 R10):** จบ Activation ติด/บน Obj -> โดน `2 dmg` หรือติด `[Disarm]`
     - **Pulse 3 (P2 R5):** ทำลาย 1 Upgrade บนหุ่นศัตรูทุกตัว หรือ ลบ 1 Energy จากหุ่นทุกตัว
     - **Pulse 4 (P2 R10 — ปิดเกม!):** หุ่นทุกตัว **ระยะ 0–2 จากจุดกลางโดน `6 dmg`** หรือ หุ่นทุกตัว **ระยะ 3+ จากจุดกลางโดน `6 dmg`**! *(ตายจาก Pulse คู่แข่งได้ VP หุ่นนั้นด้วย!)*

#### กลยุทธ์ชนะ (Phase-by-Phase Playbook)
- **กับดักมือใหม่ #1:** ยึดจุดกลางเร็วเกินไปตอน `TL 2–3` แล้วโดนคู่แข่งเดิน `TL 4–5` เข้ามา **Instant Flip** ขโมยก่อนจบ Round 5 อดทั้ง Data Core อดทั้งสิทธิ์เลือก Pulse!
- **กับดักมือใหม่ #2 (Pulse 4 Kill Trap):** ปล่อยตัวแบกเลือดเหลือ `≤6 HP` ตอนจบ Phase 2 -> โดน Pulse 4 ระเบิด `6 dmg` ตายฟรี เสีย `8–10 VP` แพ้พลิกล็อกวินาทีสุดท้าย!
- **Phase 1 (Rounds 1–10) — "Tempo Timing for Round 5 & Round 10":**
  - คำนวณ Timeline ให้มีหุ่นเดินตรง **`TL 4–5`** และ **`TL 9–10`** เพื่อเป็นคน **Instant Flip จุดกลาง (`Obj 1`) เป็นคนสุดท้าย** ก่อน Pulse 1 & 2 ทำงาน!
  - ถ้าเราคุมจุดกลางตอน Pulse 1 (R5): เจอทีม Melee (`Barbatos`/`Epyon`/`Darilbalde`) เลือก **`-1 Speed`** ทันที! ถ้าเราเล่นทีมเร็ว/กวาด Node เลือก **`+1 Speed`**.
- **Phase 2 (Rounds 1–10) — "Weaponize Pulse 3 & Survive Pulse 4":**
  - **Pulse 3 (P2 R5):** ถ้าคู่แข่งเล่น **`Unicorn`** หรือทีมสะสม Upgrade -> ยึดกลางแล้วกด **ทำลาย 1 Upgrade ทุกตัว**! ถ้าคู่แข่งเล่น **`Aerial` / `Barbatos` / `Epyon` / `Wing Zero`** -> กด **ลบ 1 Energy ทุกตัว**!
  - **Pulse 4 (P2 R10):** รักษาเลือดหุ่น VP สูงให้อยู่ที่ **`7+ HP`** (หรือเก็บ Shield / `Salvage Systems` / `Patch System` ไว้) และกะระยะ Range 2 vs Range 3+ ให้หุ่นเราเลือดเยอะอยู่โซนปลอดภัย ส่วนหุ่นคู่แข่งเลือด `≤6 HP` โดนเก็บกวาดได้ VP ฟรีตอนจบเกม!

#### Unit Pick Decision — ควรหยิบใคร / ควรตัดใคร (`Operation Shattered Vortex`)
| กลุ่มการตัดสินใจ | รายชื่อหุ่น (Mobile Suits) | เหตุผลเชิงกลยุทธ์ |
| :--- | :--- | :--- |
| **MUST PICK (เก่งพุ่งเป็น S+ บนแมพนี้)** | **`Gundam [EMS]`** (`PA01-U01`, `17 HP`, `TL 1`)<br>**`Gundam Aerial`** (`EX02-U01`, `16 HP`, `TL 1`)<br>**`Gundam Vidar`** (`ST01-U06`, `13 HP`, `TL 1`)<br>**`Barbatos Lupus Rex`** (`ST01-U03`, `17 HP`)<br>**`Unicorn Gundam`** (`EX01-U01`, `14 HP`) | • **EMS / Aerial / Barbatos (`16–17 HP`):** เลือดหนารอด **Pulse 4 (`6 dmg`)** สบายๆ และยืนคุมจุดกลาง (`Obj 1`) เพื่อฟาร์ม Data Core ได้ดีที่สุด.<br>• **Vidar:** แมพมีถึง **5 Obj** -> `AV Type-E` ติดตลอดเกม + `Claiming Vengeance` **Instant Flip จุดกลางตอน Round 5/10** จากระยะ 3 ได้แบบคู่แข่งแก้ยาก!<br>• **Unicorn:** `Newtype Destroyer` ปิดปาก Response การ์ดคู่แข่งในจังหวะชี้ขาด Round 9–10 *(ข้อควรระวัง: อย่าอัด Upgrade ใส่ Unicorn จนล้นก่อนผ่าน Pulse 3 ถ้าไม่ชัวร์ว่าคุมจุดกลางได้!)* |
| **STRONG FLEX** | **`Char's Zaku II`** (`ST01-U04`)<br>**`GM`** (`DX01-U04` + `Bold Stand`)<br>**`DX01 Guncannon`** (`DX01-U02`) | • **Char:** วิ่ง Instant Flip จุดนอก 4 มุมลุ้นโบนัส `+8 VP` + กัน Pulse *(ต้องระวังเลือด `12 HP` อย่าให้หล่นต่ำกว่า 7 ก่อน Pulse 4!)*.<br>• **DX01 Guncannon:** ยืนเฝ้าจุดกลาง + `Reactive Fire` ใครเข้ามา Instant Flip โดนฟรี `2 dmg` + Push 2 เตะออก! |
| **AVOID / BENCH (เสี่ยงสูงมากบนแมพนี้)** | **`Torohachi`** (`8 HP`)<br>**`Oggo`** (`8 HP`)<br>**`Zaku I`** (`9 HP`)<br>**`Wing Zero (EW)`** (`12 HP / 9 VP`) | หุ่นเลือด `8–10 HP` แทบจะการันตีตายฟรีจาก **Pulse 4 (`6 dmg`)** แค่โดนสะกิด `2–4 dmg` ระหว่างเกมก็แจก VP ท้ายเกมทันที! และทีมพึ่ง Upgrade หนัก (Torohachi funnel) เสี่ยงพังจาก **Pulse 3**! |

---

## 3. เจาะลึก 2 แผนที่หมุนเวียน Friendly Battle (ไม่ใช้ใน Challenger Cup Vol. 1)

---

### MAP 4: Operation Azure Fang (`ST01 Scenario 2` — Friendly Battle Rotation)

#### ข้อมูลแผนที่และกฎพิเศษ
- **Components:** `1` Base/ฝั่ง · **`8` Garrisons/ฝั่ง (`32 VP` สูงสุดในเกม!)** · `9` Upgrades · `2` Energy · **`4` Supply Crates** (`5 VP`/กล่อง เมื่อถือจบ Phase).
- **กฎเหล็กที่พลิกเกม 100%:**
  1. หยิบกล่องเมื่อ **จบ Action (ไม่จำเป็นต้องจบ Activation!)** บนช่องกล่อง (ถือได้ตัวละ 1 กล่อง) -> สามารถ **Dash เข้าไปหยิบกล่อง แล้วค่อย Advance 3 ช่องหนีออก** ได้!
  2. **ทำกล่องหล่นทันที** เมื่อหุ่นที่ถือกล่อง: **ใช้ Dash**, **โดน Push**, **โดน Pull**, หรือ **ถูกทำลาย**!

#### กลยุทธ์ชนะ & Unit Pick Decision (`Azure Fang`)
- **กลยุทธ์หลัก:** แมพนี้ **Push / Pull = ขโมยแต้ม `5 VP` ทันที!** ไม่ต้องฆ่าตัวแบกเลือด `17 HP` ให้เหนื่อย — แค่ **Pull 1** (`Barbatos` / `Epyon`) หรือ **Push 2** (`Vidar` / `EMS` / `DX01 Guncannon` / การ์ด **`Shoulder Bash`**) กล่องจะหล่นลงพื้นทันที แล้วตัวเราค่อยเดินไปเก็บแทน!
- **MUST PICK:**
  - **สายขโมยกล่อง (Push/Pull Kings):** **`Barbatos Lupus Rex`** (*Before Roll* `Pull 1` การันตี 100%!), **`Gundam Epyon`** (`Heat Rod` *Before Roll* `Pull 1`!), **`Gundam Vidar`** (`Hunter's Edge` `Push 2`), **`Gundam [EMS]`** (`Toss Away` `Push 2` + `17 HP` แบกกล่องไม่ตาย!), **`DX01 Guncannon`** (`Beam Rifle` `Push 2`).
  - **สายแบกกล่องวิ่งหนีโดยไม่ Dash:** **`Delta Plus`** (Speed สูง วิ่งด้วย Advance ล้วน + `Full System Burn` เพิ่ม Speed +3 + Hover ไม่ต้อง Dash!), **`Wing Zero EW`** (`Hover` เดินข้ามน้ำ/เนินด้วย Advance สบายๆ), **`Gundam Aerial`** (`16 HP` + `Challenge` ป้องกันตัวถือกล่อง).
- **TRAP / ข้อควรระวัง:** **`Char's Zaku II` ห้ามเป็นคนถือกล่อง!** เพราะสกิลหลักของ Char (`Three-Times Faster`, `Char Kick`, `Zaku Bazooka` free Dash) บังคับ Dash ซึ่งจะทำกล่องหล่น! ให้ใช้ Char วิ่งกวาด **8 Garrisons (`16 VP`)** และไล่ฆ่าตัวถือกล่องคู่แข่งแทน!

---

### MAP 5: Operation Gravedigger (`DX01 Scenario 4` — Friendly Battle Rotation)

#### ข้อมูลแผนที่และกฎพิเศษ
- **Components:** `1` Base/ฝั่ง · `7` Garrisons/ฝั่ง · `8` Upgrades · `2` Energy · **`6` Impassable Terrain** · **`2` Interaction Points (Fusion Charge Caches)** · **`3` Objectives เท่านั้น!** (`Obj 1` กลาง Minovsky = `5 VP`, `Obj 2 & 3` ขอบ = **`8 VP` เหมือน Sleeping Leviathan แต่เหลือจุดกลางแค่ 1 จุด!**).
- **กฎเหล็ก Fusion Charges:** หุ่นที่เดินไปจบ Movement บน Interaction Point จะได้ **2 Fusion Charge tokens** + สกิล **Command: วาง Fusion Charge สูงสุด 2 ลูกในระยะ 3** -> เมื่อศัตรูเดินไปจบที่/ติด Fusion Charge: ระเบิดทันที! **โดน `1` non-combat damage + ติด `Fracture` ทุกตัวที่อยู่บน/ติดช่องนั้น!**

#### กลยุทธ์ชนะ & Unit Pick Decision (`Operation Gravedigger`)
- **กลยุทธ์หลัก:** แย่งเก็บ Interaction Point ใน Phase 1 เพื่อวาง **Fusion Charges** ดักหน้าทางเข้า `Obj 2 & 3 (8 VP)` และดักคอขวด Impassable 6 ช่อง -> บังคับให้ศัตรูที่บุกเข้ามา **ติด `Fracture` ฟรี (`+3 dmg`)** แล้วให้ Finisher ปิดบัญชีใน 1 ที!
- **MUST PICK:**
  - **`Gundam Epyon (EW)` (`ST01-U05`):** แมพนี้ปลดล็อกร่างทองของ Epyon! Fusion Charge แจก **`Fracture`** อัตโนมัติ -> Epyon ได้ทั้ง **`Exploit Weakness` (`+2 Str` = 9–10 เต๋า)** และกินโบนัส **`+3 dmg` จาก Fracture** ในสวิงเดียว!
  - **`Zeong` + `Zaku Minelayer` + `Char's Zaku II`:** **`Judgement of Zeon`** บวกดาเมจ non-combat ให้ **Fusion Charge** ด้วย (`1 -> 2 dmg + Fracture`), ผสมกับ **Space Mines (`3 dmg`)** + การ์ด **`Colony Suppression`** (โดน Fusion Charge ปุ๊บติด **Fracture + Slow** ทันที!!).
  - **`DX01 Guncannon` / `Barbatos` / `EMS`:** ผลัก/ดึงศัตรูเข้ากอง Fusion Charge + `Reactive Fire`!
  - **`Darilbalde` + `Aerial`:** วาร์ปข้าม Impassable 6 ช่องและข้ามดง Fusion Charge ไม่เหยียบกับดัก!
- **AVOID / DROP TIER:** **`Gundam Vidar` ดรอปลง 1 เทียร์บนแมพนี้!** เพราะแมพมีแค่ **3 Objectives** (ไม่ใช่ 4 หรือ 5) ทำให้การคุม 2 จุดพร้อมกันเพื่อเปิดสกิล `AV Type-E` ยากขึ้นมากและบังคับให้ต้องปะทะเร็ว.

---

## 4. ระบบตัดสินใจเลือกหุ่น (`Pre-Match Unit Pick & 4→3 Sideboard Decision Tree`)

ใช้ Flowchart นี้ได้ทั้ง **ก่อนจัดทีม 3 ตัว (Standard)** และ **ช่วง 5 นาทีก่อนแข่ง Challenger Cup (`4 MS / 12 Tactics → 3 MS / 9 Tactics`)**:

### Step 1: เช็กแผนที่ก่อนเสมอ ("Map First, Matchup Second")
| ถ้าสุ่มเจอแผนที่... | คำถามแรกที่ต้องถาม | หุ่นที่ควร "ล็อกลงสนาม (Keep)" | หุ่นที่ควร "นั่งสำรอง (Bench)" |
| :--- | :--- | :--- | :--- |
| **Sleeping Leviathan** *(Top 8)* | ใครวิ่งกวาดปีก `8 VP` + Garrison ได้เร็วสุด? | ตัวเร็ว `TL 1–2` (`Char`, `Vidar`, `Delta Plus`, `Wing Zero`) | ตัวช้า `TL 3–4` / ปืนป้อม (`Guntank`, `DX01 Gundam`) |
| **Operation Lockdown** *(Top 4)* | ใครข้าม/ยิงทะลุ **9 Impassable** หรือปิดคอขวดได้? | `Darilbalde`+`Aerial`, `Zaku Minelayer`+`Zeong`, `Guntank`, `EMS`, `DX01 Guncannon` | สไนเปอร์ต้องการเลนเปิด (`Delta Plus`, `Pharact`) หรือหุ่น Melee ไม่มีตัววาร์ป/Push |
| **Shattered Vortex** *(Final)* | ใครเลือด **`13–17 HP`** (รอด Pulse 4 `6 dmg`) + Instant Flip `TL 5/10` ได้? | `EMS (17)`, `Barbatos (17)`, `Aerial (16)`, `Vidar`, `Unicorn` | หุ่นเลือดบาง `8–10 HP` (`Torohachi`, `Oggo`, `Zaku I`, `Ball`) |
| **Azure Fang** *(FB)* | ใครมี **Push/Pull** (ตีกล่องหล่น) + วิ่ง Advance โดยไม่ Dash? | `Barbatos`, `Epyon`, `EMS`, `Vidar`, `Delta Plus`, `Wing Zero` | อย่าใช้ `Char` แบกกล่อง; ตัดหุ่นไร้ Push/Pull และไร้ Speed |
| **Gravedigger** *(FB)* | ใครกินโบนัสจาก **Fusion Charge (`Fracture`)** และรับมือแมพ **3 Obj** ได้? | `Epyon`, `Zeong`, `Zaku Minelayer`, `Darilbalde`, `DX01 Guncannon` | `Vidar` (คุม 2/3 Obj ยากกว่าแมพอื่น) |

### Step 2: เช็ก Open List 4 ตัวของคู่แข่ง (`Matchup Counter-Pick Matrix`)
เมื่อเปิดดูรายชื่อ 4 ตัว + การ์ด 12 ใบของคู่แข่งใน BTG (ช่วง 5 นาทีก่อนแข่ง Challenger Cup):

| ถ้าคู่แข่งมีหุ่นตัวนี้ใน Pool... | หุ่น/การ์ดที่เราควร **Keep** เพื่อแก้ทาง | หุ่น/การ์ดที่เราควร **Cut/Bench** |
| :--- | :--- | :--- |
| **`Unicorn Gundam`** (`EX01-U01`) | **Keep:** `Aerial`/`Pharact`/`Darilbalde` + **`Dismantle`**, **`Char` (`Checkmate`)**, `Breaker Sweep`, `Breaking Blow`, `Neutralize` (ทำลาย Upgrade ให้หมด!) | **Cut:** การ์ด **Response** เกินจำเป็น (โดน `Newtype Destroyer` ปิดปากหมด!) |
| **`Gundam [EMS]`** หรือ **`Aerial`** (`Challenge` Tank) | **Keep:** **AoE** (`Wing Zero`, `Epyon War Edge`, `Guntank`) เพราะ AoE ทะลุ `Challenge`! หรือตัวดึง/ผลักตัวแทงก์ให้หลุดระยะ 2 (`Barbatos`, `Vidar`, `Shoulder Bash`) | **Cut:** ตัวตีเดี่ยวระยะ 1 ที่ไม่มีวิธีทะลุแทงก์ |
| **ทีม `WFM` (`EX02` RWS)** | **Keep:** **`Char's Zaku II`** (Dash + Char Kick เก็บ RWS กินฟรี `2 VP`!), **`Unicorn`** (ปิดปาก `BIT Shield`/`Linked Strike`!), ตัวมี AoE | **Cut:** หุ่นที่ไม่มีวิธีจัดการ RWS หรือแพ้ `Dismantle` (`Torohachi` / `Unicorn` ถ้ายืนเดี่ยวไม่ระวัง) |
| **ทีม `Zeong` + `Zaku Minelayer`** (Non-Combat) | **Keep:** หุ่นเลือดหนา (`EMS`, `Barbatos`, `Aerial`), ตัวล้วงระยะไกลรีบเก็บ `Zeong (13 HP / 9 VP)` ก่อน, `Patch System` (ล้าง Fracture/Slow จาก `Colony Suppression`) | **Cut:** หุ่นเลือดบาง `8–11 HP` ที่จะตายเพราะ Mines + Chip |
| **ทีม Triple High-VP (`9–10 VP` ล้วน)** | **Keep:** หุ่น VP ต่ำ (`Vidar 7`, `Char 7`, `Rick Dom 6`, `GM 6`, `Delta Plus 7`) + **`Underdog Strike` (`+4 Str`)** + **`Grunt's Guard` (`-4 Dmg`)**! | **Cut:** ตัว `9–10 VP` ที่เทรดไม่คุ้ม |
| **ทีม Low-VP Swarm (`5–7 VP` เยอะ)** | **Keep:** ตัวมี AoE / `TL 2 Str 4` เก็บกวาดไว (`Char`, `Wing Zero`, `Epyon`), `Defensive Matrix` | **Cut:** **`Underdog Strike`** & **`Grunt's Guard`** ทิ้งทันที (การ์ดตายแน่นอน!) |

### Step 3: เช็กกฎ Legality สุดท้ายก่อนคว่ำการ์ด (30 วินาทีสุดท้าย!)
1. **มีตัว `Start TL 1–2` อย่างน้อย 1 ตัวไหม?** (กันเสียจังหวะเปิดเกมและโดนแย่ง Upgrade/Garrison).
2. **มีตัวตี Garrison ด้วย `TL 2` (`Str 3–4`) หรือ Non-Combat Ping ไหม?**
3. **การ์ดทั้ง 9 ใบถูกกฎด้วยหุ่น 3 ตัวที่เลือกหรือไม่?** (ห้ามหลงเหลือ Signature Card ของตัวที่จับนั่งสำรอง หรือ White-Tag Card ที่ไม่มีหุ่นสังกัดนั้นลงสนาม!).

---

## 5. ไอเดียคอนเทนต์เฉพาะทางสาย Map & Unit Pick (`@tk.tabletop`)

| # | รูปแบบคลิป | ไอเดีย Hook ภาษาไทย | จุดขายที่คนดูต้องกด Save! |
| :---: | :--- | :--- | :--- |
| 1 | **9:16 Strategy Series (EP 1/3)** (`40s`) | *"ลงแมพ Sleeping Leviathan อย่าไปบวกตรงกลาง! มือโปรชนะกันที่ปีก `8 VP`"* | ชี้คณิตศาสตร์ `16 VP` ปีก vs `10 VP` กลาง + 3 หุ่นที่เก่งสุด (`Char` / `Vidar` / `Delta Plus`) |
| 2 | **9:16 Strategy Series (EP 2/3)** (`40s`) | *"แมพ Top 4 Operation Lockdown: 9 กำแพงตัน! หุ่นตัวไหนโกงสุดในซอยแคบ?"* | `Darilbalde` วาร์ปข้ามกำแพง vs `Zaku Minelayer` อุดซอย vs `Guntank` ยิงทะลุกำแพง |
| 3 | **9:16 Strategy Series (EP 3/3)** (`45s`) | *"แมพรอบชิง Shattered Vortex: ห้ามหยิบหุ่นเลือดต่ำกว่า 11 เด็ดขาด! (ระเบิด `6 dmg` ท้ายเกม)"* | อธิบาย Instant Flip + 4 Pulses + สูตรจัดทีมรอด Pulse 4 (`EMS`/`Aerial`/`Barbatos`/`Vidar`) |
| 4 | **9:16 Secret Rule Short** (`35s`) | *"เล่น Azure Fang ผิดกันครึ่งโลก! ห้ามให้ Char ถือกล่องเด็ดขาด — เพราะ Dash = กล่องหล่น!"* | กฎลับจบ Action หยิบกล่อง + Push/Pull ขโมยกล่องฟรี (`Barbatos` / `Epyon` / `Shoulder Bash`) |
| 5 | **9:16 Combo Discovery** (`40s`) | *"แมพ Gravedigger ทำให้ Epyon & Zeong พุ่งขึ้น S-Tier ทันที! (คอมโบ Fusion Charge)"* | Fusion Charge แจก `Fracture` ฟรี -> Epyon ตี `10 เต๋า +3 dmg` / Zeong บวกดาเมจระเบิด + `Colony Suppression` |
| 6 | **9:16 Decision Framework** (`45s`) | *"5 นาทีก่อนแข่ง Challenger Cup! สูตรตัดหุ่น `4 เหลือ 3` แบบมือโปร (ดูแค่ 3 ข้อ)"* | สอน Decision Tree 3 ขั้น: เช็กแมพ -> เช็ก Open List คู่แข่ง -> เช็กกฎ Tag Legality! |
