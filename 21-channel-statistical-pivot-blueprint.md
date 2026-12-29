# `@tk.tabletop` — แผนรีแบรนด์ & Pivot ช่องสู่สาย Statistical Analysis ("Tabletop Data & Math Lab")

> **สถานะ:** พร้อมใช้งานจริง (อัปโหลด Branding + แก้ Metadata คลิปเก่าได้ทันที)  
> **Baseline Audit (26 ธ.ค. 2026):** ช่อง `tk.tabletop` (`@tk.tabletop`, Channel ID: `UCYWlj3NlKbLrAYggTQGUfvg`) · เปิดช่อง **21 ธ.ค. 2026** · **2 Subscribers** · **2 Shorts** · **769 Total Views** · **0 Long-Form Videos** (ไม่มีแท็บ `Videos` / `Home`) · Bio / Banner / Description / Pinned Comment ว่าง · ทั้ง 2 คลิปมีป้าย `Made with AI`  
> **Engine & Data Source:** [gundam_stats_engine.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/gundam_stats_engine.py) (`n = 100,000`, seed `20261226`, D10 `4+ Hit / 9+ Crit`, `Zero System 7+ Crit`) → [ANALYTICS_SUMMARY.md](file:///c:/Time/Project/Gundam%20Assemble/database/analytics/ANALYTICS_SUMMARY.md)

---

## 1. สินทรัพย์ Branding ช่อง (พร้อมอัปโหลดเข้า YouTube Studio)

| สินทรัพย์ | ไฟล์ (Rendered ผ่าน HarfBuzz/Chromium) | ขนาด / Safe Zone |
| :--- | :--- | :--- |
| **Avatar / Profile Picture** | [tk-tabletop-avatar.png](file:///c:/Time/Project/Gundam%20Assemble/assets/channel-branding/tk-tabletop-avatar.png) | `1000×1000 px` (Hex Crest + Gold Wing Emblem + Black-Gold Die + `TK TABLETOP` — คมชัดแม้ครอปวงกลมเล็ก 36px) |
| **Channel Banner** | [tk-tabletop-banner.png](file:///c:/Time/Project/Gundam%20Assemble/assets/channel-branding/tk-tabletop-banner.png) | `2560×1440 px` (Multi-Game `TK TABLETOP` Safe Zone `1546×423 px` เห็นครบทั้งมือถือ/เดสก์ท็อป/ทีวี · เจนซ้ำ/เปลี่ยนโมเดลได้จาก [generate_channel_branding.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/generate_channel_branding.py)) |

### Copy-Paste YouTube Channel Bio (`About / Description`)
```text
ห้องแล็บกลยุทธ์และสถิติเกมโต๊ะ (Tabletop Wargames, Miniatures & Board Games) — วิเคราะห์เมต้า การจัดทีม จัดเด็ค แผนการเล่น และความน่าจะเป็นด้วยตัวเลขจริง ไม่เดา ไม่ไบแอส

ซีซั่นนี้เจาะลึก Gundam Assemble แบบจัดเต็ม:
• จัดทีม 3 ตัว & เด็ค 9 การ์ด (และ 3 ทีม 12 หุ่น 36 การ์ดไม่ซ้ำสำหรับ Challenger Cup)
• กลยุทธ์รายแมพ + สูตรตัดสินใจเลือกหุ่น/ตัด Sideboard 4→3 ก่อนลงโต๊ะ
• คำนวณสถิติลูกเต๋า (D10 Math & Python Simulation n = 100,000 รอบ)

อัปโหลด Shorts 32–45 วิ และคลิปยาว 16:9 เจาะลึกเมต้าทุกสัปดาห์
อยากให้วิเคราะห์เกมโต๊ะ ทีม หรือคอมโบไหน คอมเมนต์ใต้คลิปได้เลยครับ!
```

### Channel Keywords (ใส่ใน YouTube Studio → Settings → Channel)
```text
TK Tabletop, บอร์ดเกม, Tabletop Wargame, กลยุทธ์บอร์ดเกม, สถิติบอร์ดเกม, Tabletop Math, Wargame Probability, Gundam Assemble, กันดั้มแอสเซมเบิล, Gundam Assemble ไทย, Challenger Cup, จัดทีม Gundam Assemble, การ์ด Tactics, Miniatures Wargame, Board Game Strategy
```

### โครงสร้าง Playlists & Shorts-to-Long-Form Funnel
1. **`Challenger Cup Prep — เตรียมลงแข่งจริง`** *(กติกา 12 หุ่น 36 การ์ด, นาฬิกาหมากรุก 30 นาที, สูตรตัด Sideboard `4→3`)*
2. **`Team Comp & Tactics Deck Lab`** *(จัดทีมเมต้า, 15 การ์ดแท็กขาวข้ามสังกัด, กฎเด็ค `6-of-9`, Mythbuster ไม่มีลิมิต VP)*
3. **`Map Strategy Guide — เจาะลึก 5 แผนที่แข่งจริง`** *(Sleeping Leviathan, Lockdown, Shattered Vortex, Azure Fang, Gravedigger)*
4. **`D10 Math Showdown — สถิติ 100,000 รอบ`** *(เทียบการ์ด & คอมโบด้วย Python เช่น `Interference` vs `Quick Block`, `Epic Shot`, `Zero System`)*
5. **กฎ Funnel (`Related Video`):** ทันทีที่ปล่อย **Long-Form #1 (`16:9`, 8–12 นาที)** เพื่อเปิดแท็บ `Videos` ให้ตั้งค่า **Related Video** ของ Shorts ทุกคลิปชี้กลับมาที่คลิปยาวนั้น พร้อมอัปเกรดเวลา Shorts จาก `1:29–1:44` เป็น **`32–45 วินาที`** เพื่อดัน Completion Rate!

---

## 2. Proprietary Metrics ประจำช่อง (ดัชนีมาตรฐานที่ใช้ซ้ำทุกคลิป)

| ดัชนี | สูตร / ความหมาย | ทำไมคนดูสาย Data ถึงจำช่องได้ |
| :--- | :--- | :--- |
| **`ED` (Expected Damage)** | ค่าเฉลี่ยดาเมจจริงต่อ 1 การโจมตี (รวมโบนัส Crit ตามกฎเป๊ะ ไม่นับซ้ำ) | ตัดความรู้สึก *"รู้สึกว่ายิงแรง"* ออกไป |
| **`ED/TL`** | `ED ÷ Timeline Cost` | เทียบอาวุธ `TL 2 / TL 3 / TL 4` แบบแฟร์ที่สุด |
| **`ED vs 1-Shield`** | ดาเมจเฉลี่ยเมื่ออีกฝั่งมี Shield ลด `1` ต่อการโจมตี (ต่ำสุด `0`) | เผยจุดตายของอาวุธตีหลายฮิต (เช่น `Vidar Handguns`!) |
| **`P(Kill 12 / 15 HP)`** | ความน่าจะเป็น One-Shot ศัตรู `12 HP` หรือ `15 HP` จาก Simulation `100,000` รอบ | ตัวเลขเข้าใจง่าย เห็นปุ๊บเถียง/เซฟปั๊บ |
| **`HP/VP`** | `HP ÷ VP` *(ยิ่งสูง = ยิ่งอึดเมื่อเทียบกับแต้มค่าหัว VP ที่คู่แข่งจะได้ตอนเราตาย)* | วัดความคุ้มค่าความเสี่ยงค่าหัว (Bounty Durability) เพราะเกมนี้ไม่มีลิมิต VP ตอนจัดทีม! |
| **`CV` (Volatility)** | `SD ÷ ED` (ยิ่งต่ำยิ่งเสถียร ยิ่งสูงยิ่งวัดดวง) | แยกตัว "สายชัวร์" กับตัว "สายพนันคริ" |

---

## 3. Retroactive Metadata Upgrade Pack (ก๊อปวางแก้ 2 Shorts เดิมบน YouTube Studio ได้ทันที)

### คลิปเดิม #1: Char's Zaku II (`fJEKyllQthY` · ปัจจุบัน `709 views` / `14 likes` / `1:44`)
- **แนะนำปรับ Title (คงความแรงเดิม + SEO):** `ทำไม Char's Zaku II (7 VP) เลือด 12 แต่ยังติด S-TIER? ST01 Math #Shorts`
- **Description (ก๊อปวางแทนชื่อซ้ำ):**
```text
พิสูจน์ Char's Zaku II (ST01-U04 · 7 VP · 12 HP · Start TL 2) ด้วย Python Monte Carlo Simulation (n = 100,000 รอบ | D10: 4+ Hit, 9–10 Crit):
• Heat Hawk (TL 2 | 4d): ED = 2.80 | ED/TL = 1.40 | แปะ Fracture
• Zaku Bazooka (TL 4 | 7d): ED = 6.48 | ED/TL = 1.62 | ฟรี Dash TL 0
• Checkmate (+Acc 2 -> 2+ Hit): ED พุ่งเป็น 7.88 (CV ลดจาก 0.25 -> 0.15!) + ทำลาย 1 Upgrade
• Checkmate + Char Kick (+1 auto): ED = 8.88 DMG (ED/TL = 2.22!)

สรุป: ถึง HP 12 (HP/VP = 1.71) แต่ Accuracy +2 ลดความผันผวนจนการันตีดาเมจ + ทำลาย Upgrade ถาวร นี่คือเหตุผลที่ติด S-TIER ครับ!

#GundamAssemble #ST01 #CharsZakuII #TabletopMath #Shorts
```
- **Pinned Comment (ก๊อปไปปักหมุด):**
```text
📊 ตารางเลขจริง Char's Zaku II (Simulation 100,000 รอบ | D10 4+ Hit, 9+ Crit)
• Heat Hawk (4d, TL 2): ED 2.80 | ED vs 1-Shield 1.81 | P(Crit 1+) 59.0%
• Zaku Bazooka (7d, TL 4): ED 6.48 | ED vs 1-Shield 5.48 | CV 0.25
• Bazooka + Checkmate (2+ Hit): ED 7.88 | CV 0.15 (นิ่งขึ้นมาก!)
• + Char Kick (+1 auto dmg): ED 8.88 | ED/TL 2.22

คำถามชวนถก: ถ้าต้องเลือกระหว่าง Char (7 VP) กับ Vidar (7 VP) เป็นตัวหลักคุมค่าหัวต่ำ คุณล็อกใครลงก่อน? 👇
```

### คลิปเดิม #2: Gundam Vidar (`jjRPz3e4wb0` · ปัจจุบัน `118 views` / `1 like` / `1:29`)
- **แนะนำปรับ Title (เปลี่ยนเป็น Stat Hook ที่คนหยุดดู):** `Gundam Vidar (7 VP): Handguns 3d×2 vs Burst Saber 8d อันไหนคุ้มกว่า? #Shorts`
- **Description (ก๊อปวางแทนหน้าว่าง):**
```text
พิสูจน์ Gundam Vidar (ST01-U06 · 7 VP · 13 HP · Start TL 1) ด้วย Python Monte Carlo Simulation (n = 100,000 รอบ | D10: 4+ Hit, 9–10 Crit):
• HP/VP = 1.857 (อันดับ 2 ใน ST01 รองจาก RX-78-2 ที่ 1.875) + Start TL 1 ไวสุดในกล่อง!
• Handguns (TL 3 | 3d + Repeat 3d เมื่อเข้า ≥1 dmg): ED = 4.14 | ED/TL = 1.38 | ED vs 1-Shield ร่วงเหลือ 2.22 (-46%!)
• Burst Saber (TL 4 | 8d, Crit +2): ED = 7.27 | ED/TL = 1.82 | ED vs 1-Shield = 6.27
• Burst Saber + AV Type-E (9d): ED = 8.03 | ED/TL = 2.01

บทสรุปสาย Stats: Handguns เหมาะตอดฟรี/ยิงตัวไม่มีโล่ แต่เจอโล่เมื่อไหร่ต้อง Burst Saber เท่านั้น!

#GundamAssemble #ST01 #GundamVidar #TabletopMath #Shorts
```
- **Pinned Comment (ก๊อปไปปักหมุด):**
```text
📊 ตารางเลขจริง Gundam Vidar (ST01-U06 · 100,000 รอบ)
• Handguns (3d×2, TL 3): ED 4.14 | ED/TL 1.38 | vs 1-Shield: 2.22 (โดนหัก 2 รอบ!)
• Burst Saber (8d, TL 4): ED 7.27 | ED/TL 1.82 | vs 1-Shield: 6.27 | CV 0.22
• + AV Type-E (9d, TL 4): ED 8.03 | ED/TL 2.01

📌 คลิปถัดไปจะเจาะลึกกติกาแข่ง Challenger Cup + กลยุทธ์เลือกการ์ด Tactics กดติดตามรอเลยครับ!
```

---

## 4. แผน 5 คลิปแรกหลัง Pivot (4 Shorts `38–45s` + 1 Long-Form `16:9` เปิดแท็บ `Videos`)
*(อัปเดตล่าสุด 29 ธ.ค. 2026: สำหรับแผนเต็ม 60 วันสู่ 1,000+ ผู้ติดตามที่ผสาน Competitive Team Comp / Tactics / Map Strategy ดูที่ [`22-goal-1000-subs-growth-blueprint.md`](22-goal-1000-subs-growth-blueprint.md) และ [`23-first-10-breakthrough-shorts-scripts.md`](23-first-10-breakthrough-shorts-scripts.md))*

| # | รูปแบบ & ความยาว | Stat Hook (`Myth → Math → Verdict`) | ตัวเลขจริงจาก Engine | กราฟพร้อมใช้ |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Short · `85.28s` (`1.05×`)** (`EP 07` Pilot — **FINAL READY** · แนะนำตัดฉบับ `42s` เพิ่มด้วย) | *"คอมโบ Epic Shot ของ RX-78-2 จะมีโอกาส One-Shot Char's Zaku II HP 12 ได้กี่ %?!"* | `0/1 เพื่อน = 0%` · `2 เพื่อน 11d = 11.0%` · `11d + Fracture = 75.2% (54.4% vs 1-Shield)` | [FINAL MP4](file:///c:/Time/Project/Gundam%20Assemble/canva/Gundam%20Assemble/EP07/EP07-Gundam-Assemble-FINAL.mp4) · [s01](file:///c:/Time/Project/Gundam%20Assemble/assets/analytics-charts/ep07-s01-vs-intro-9x16.png), [s02](file:///c:/Time/Project/Gundam%20Assemble/assets/analytics-charts/ep07-s02-range3-diagram-9x16.png), [s03](file:///c:/Time/Project/Gundam%20Assemble/assets/analytics-charts/ep07-s03-epic-shot-allies-9x16.png), [s04](file:///c:/Time/Project/Gundam%20Assemble/assets/analytics-charts/ep07-s04-upgrade-vs-fracture-9x16.png), [s05](file:///c:/Time/Project/Gundam%20Assemble/assets/analytics-charts/ep07-s05-verdict-summary-9x16.png) · Skill: [gundam-stat-showdown-analysis](file:///c:/Time/Project/Gundam%20Assemble/.agents/skills/gundam-stat-showdown-analysis/SKILL.md) |
| **2** | **Short · `~40s`** | *"Zero System คริ 7–10 แรงขึ้นจริงกี่ %?! เทียบ Twin Buster Rifle 20% vs 40% Crit (100,000 รอบ)"* | `6d` control `9+` = `5.39 ED` → `7+` = `6.55 ED (+21.5%)` · `12d` = `12.08 ED / 66.4% Kill 12 HP` | *(เจนจาก `gundam_stats_engine.py`)* |
| **3** | **Short · `~40s`** | *"Handguns 3d×2 vs Burst Saber 8d: ทำไมโล่ 1 ใบทำให้ปืนคู่ Vidar ดาเมจหาย 46%?!"* | `4.14 → 2.22 DMG (-46.4%)` vs `Burst Saber 7.27 → 6.27` | [st01-vidar-16x9](file:///c:/Time/Project/Gundam%20Assemble/assets/analytics-charts/st01-vidar-handguns-vs-saber-16x9.png) |
| **4** | **Short · `~45s`** | *"จัดอันดับ 12 ทีม ST01 (สายคุมค่าหัวต่ำ ≤ 25 VP) ด้วย Python: ทีมไหน `Sum ED/TL` สูงสุดแบบไม่ใช้ความรู้สึก?"* | `#1: RX-78-2 + Epyon + Vidar = 24 VP (Sum ED/TL 5.60, HP 43)` *(หมายเหตุ: กฎจริงไม่มีลิมิต VP แต่คุมค่าหัวต่ำช่วยกันแจกแต้ม!)* | [st01-master-scatter-16x9](file:///c:/Time/Project/Gundam%20Assemble/assets/analytics-charts/st01-master-scatter-16x9.png) |
| **5** | **Long-Form #1 · `16:9` · `7–10 นาที`** | **ผ่ากล่อง ST01 ด้วย Python Simulation 100,000 รอบ: ตัวไหนเก่งจริง ตัวไหนกับดัก และทีมคุมค่าหัวต่ำที่เลขดีที่สุด!** | ใช้ครบทั้ง 6 ตัว + คอมโบหลัก + ทีม ST01 ที่ค่า `ED/TL` & `HP/VP` ดีที่สุด + Top Cross-Set (`RX-78-2 + Vidar + Aerial = 5.78`) | เปิดแท็บ `Videos` + ผูก `Related Video` ให้ Shorts #1–4 |

### โครงสร้างสคริปต์ Long-Form #1 (`16:9` · `7–9 นาที`)
1. `0:00–0:45` **Intro & Methodology:** ทำไมไม่ใช้ความรู้สึกตัดสิน Tier — โชว์โค้ด Python `n=100,000`, กฎ D10 `4+ Hit / 9+ Crit`, และผล Sanity Check ตรงสูตรคณิตศาสตร์ `100%`
2. `0:45–2:00` **ST01 Scatter Plot Overview:** เปิด [st01-master-scatter-16x9.png](file:///c:/Time/Project/Gundam%20Assemble/assets/analytics-charts/st01-master-scatter-16x9.png) อธิบาย `HP/VP` vs `Best Base ED/TL`
3. `2:00–4:30` **ผ่าตัวหลอก & ตัวโกง (3 Deep Dives):**
   - `Vidar`: ทำไม `Handguns` โดนโล่หัก `46%` ([st01-vidar-handguns-vs-saber-16x9.png](file:///c:/Time/Project/Gundam%20Assemble/assets/analytics-charts/st01-vidar-handguns-vs-saber-16x9.png))
   - `Wing Zero`: `Zero System` เพิ่มดาเมจ `+21.5%` และ `P(Crit)` `73.6% → 95.2%`
   - `RX-78-2` vs `Epyon`: เลข Base สูสี แต่แพ้ `Utility` + `Exploit Weakness` + `Deactivate ≠ Destroy`
4. `4:30–6:15` **จัดอันดับทีม ST01 (สายคุมค่าหัวต่ำ ≤ 25 VP vs ไม่มีลิมิต):** เทียบ `#1` (`RX-78-2 + Epyon + Vidar = 24 VP, 5.60`) vs `#6` (`RX-78-2 + Char + Vidar = 22 VP, Start TL 1.67 เร็วสุด!`)
5. `6:15–7:30` **Cross-Set Preview (`EX01 / EX02 / DX01`):** ทำไม `RX-78-2 + Vidar + Aerial` ทำลายสถิติ `Sum ED/TL = 5.78` และเกริ่นตอนหน้า!

---

## 5. 6 สูตร Stat Hook (`Myth → Math → Verdict`) สำหรับทำ Shorts ต่อเนื่อง

1. **Dice Split Illusion:** *"ทอย `[X]` เต๋า 2 รอบ vs `[Y]` เต๋า 1 รอบ — สถิติ 100,000 รอบบอกว่าอันไหนคุ้มกว่า?"*
2. **Shield Tax Trap:** *"รู้ไหมว่าโล่แค่ 1 ใบ ทำให้ดาเมจของ `[ชื่ออาวุธ]` หายไปถึง `[Z]%`!"*
3. **One-Shot Reality Check:** *"คอมโบ `[N]` เต๋าที่ทุกคนอวย — โอกาส One-Shot ตัว `12 HP` จริงๆ แค่ `[P]%`!"*
4. **Equal-TL Face-Off:** *"จ่าย `TL` เท่ากันเป๊ะ (`TL 3`) — `[Unit A]` vs `[Unit B]` ใครรีดดาเมจต่อเทิร์นชนะ?"*
5. **Buff Value Quantified:** *"สกิล `[ชื่อสกิล]` เพิ่มดาเมจจริงกี่ %? (เทียบ Control Group 100,000 รอบ)"*
6. **Base Stat Trap (Anti-Tier-Inflation):** *"เลข `HP/VP` สูงสุดในกล่อง… แต่ทำไม Simulation กับกฎจริงยังให้แค่ `B-TIER`?"*

---

## 6. Visual Reference Benchmark (`@mathhammershowdowntv` `HZCWxaT2C1w` → `@tk.tabletop` Adaptation)

สรุปสิ่งที่วิจัยและนำมาประยุกต์จาก YouTube Short ตัวอย่าง (`https://youtube.com/shorts/HZCWxaT2C1w` — `Can Sicarius and the Victrix Guard Kill Angron?`, `28s`, `1080×1920`) เข้ากับระบบมาตรฐานของช่อง (บันทึกสเปกเต็มไว้ที่ [overlay-safe-zones-and-design.md](file:///c:/Time/Project/Gundam%20Assemble/.agents/skills/gundam-assemble-reel-production/references/overlay-safe-zones-and-design.md) Section 3F):

| องค์ประกอบต้นฉบับ (`HZCWxaT2C1w`) | การปรับใช้กับ `@tk.tabletop` (ภาษาไทย + Safe Zones) |
| :--- | :--- |
| **Palette & Mood:** พื้นดำ `#08080A` + ทอง `#ECCB69` + แสงสปอตไลท์หลังโมเดล | ใช้ชุดสี Obsidian `#08080A` + Gold `#ECCB69` พร้อมลำแสงทองจางๆ และฝุ่นทองลอยใน `render_ep07_stat_animations.py` |
| **Fonts:** Sans-serif หนาเรขาคณิต ไร้กรอบ (ขาว + ไฮไลต์ทอง) | ใช้ **`Kanit ExtraBold`** (`48–190 px` สำหรับหัวข้อ, `VS`, ตัวเลข `%`, ป้าย `-4°`) + **`Prompt SemiBold`** (`>= 26 px` สำหรับสเปกและ bullet) ผ่าน Chromium/HarfBuzz เท่านั้น |
| **Diagonal `VS` Intro (`0:00`):** แบ่งทแยงทอง-แดง + `VS` ยักษ์กลางจอ | ปรับเป็น `S01` (`ep07-s01-vs-intro-anim.mp4`) แสดง `RX-78-2` + การ์ด `ST01-T01 Epic Shot` vs `CHAR'S ZAKU II (8 VP · 12 HP)` ตั้งแต่เฟรม `0` |
| **Persistent Header & Scenario Pills:** วางตำแหน่งเดิมเป๊ะทุก Scenario | ล็อกหัวข้อ 2 บรรทัด + `SCENARIO` pill ทองทึบ + Dice pill ขอบทอง ที่ **`X: 60–885`, `Y: 290–545`** (หลบขอบบน/ปุ่มขวา YouTube Shorts) |
| **Segmented HP Bar:** หลอดเลือดแบ่งช่องลดจริงทีละฮิต (เขียว → แดงคล้ำ) | หลอดเลือด `CHAR'S ZAKU II` **12 ช่อง** (`Y: 564–684`) ลดจาก `12/12` → `6/12` → `4/12` → `2/12` → **`0/12 HP`** |
| **Dice Outcome Tiles + Modal Card:** ช่องผลเต๋า `MISS / -1 / -3 CRIT` + การ์ดสรุป `%` | จำลองผล D10 ต่อเนื่อง พร้อมกล่อง **`11.0% โอกาสยิงดับ`** ใน `S03` และ `+3 FRAC` ใน `S04` |
| **`-4°` Tilted Climax Stamp + Defeated Cutout:** ป้ายทองเอียงพาดทับฉากมืด + โมเดลฝั่งแพ้เป็นขาวดำ | ป้ายทองเอียง `-4°` **`75.2% โอกาสยิงดับ!`** และ **`ทำได้จริง · แต่เกิดยาก!`** พร้อมตัดภาพ `Char's Zaku II` เป็นสีเทามืด (`0/12 HP`) |
| **Bottom Cutout Stage (`Y: 1320–1880`):** วางโมเดลจริงด้านล่างสุด ไม่ชน UI ข้อมูล | ดึง Cutout จริงจากภาพ Bandai (`extract_miniature_cutouts.py` — ลบพื้นขาวแบบ BFS ไม่กินเกราะขาว RX-78-2) โดย **ไม่วางตัวเลขสำคัญ** ในโซนล่าง |
