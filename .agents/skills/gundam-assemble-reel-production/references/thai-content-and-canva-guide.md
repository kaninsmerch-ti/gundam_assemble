# Thai Market Content Rules, TTS Phonetics & Canva API Gotchas

Quick reference for executing the `gundam-assemble-reel-production` skill consistently across all episodes.

---

## 1. Thai TikTok / YouTube Hobby Tone Rules
- **No Product Pitch in 0–3s:** Open with a relatable hobby pain point (*"สายต่อกันพลาเคยเป็นปะ..."*), an outsider question (*"กาชาปองหรือ Warhammer กันดั้ม?"*), or a live dramatic tabletop turn — never a Bandai TV ad announcement.
- **Honesty Kills Ad-Blocker (*ติเพื่อให้อวยเนียน*):** Mention 1–2 genuine real-player quirks (paper terrain creases, unpainted grey plastic, tiny 5cm size, stock shortages) before explaining why the game is fun.
- **Peer-to-Peer Spoken Thai:** Use natural phrasing (`เคยเป็นปะ`, `เอาจริงนะ`, `ตอนแรกก็ลังเล`, `งบพันต้นๆ`) instead of stiff textbook Thai (`คุณ...`, `ครบจบในกล่องเดียว`, `การันตี`).
- **One Clear Angle Per Video:** Do not dump 8 specs into one 30s video. Target `32–38s` for **Fast-Track Unit Reviews** (`~105–130` Thai words) or `38–46s` for **6-Scene Deep Dives** at natural conversational pace (`+6%` to `+8%` on `th-TH-NiwatNeural` for stories; `+10%` for punchy tips/PSAs).
- **Anime Lore / Meme Callback:** Include **1 quick anime-accurate flavor hook or meme tie-in** (e.g., *Witch from Mercury* bit swarm, *IBO* Alaya-Vijnana, Char's 3× speed) — proven on Thai Shorts to spark nostalgic comment threads alongside tabletop strategy talk.
- **Custom Paint / Visual Signature Hook:** When filming real painted miniatures, highlight any custom color scheme or detail work (`"สีนี้เพ้นท์แนว Lfrith..."`) — custom-painted hero minis draw up to **5× more hobbyist comments** than stock paint jobs at equal views.
- **Rotate Format Every Episode:** Alternate between *Honest Hobby Friend* (Option A), *Buyer Warning PSA*, *Roast-Then-Price-Flip*, *Live 1-Turn ASMR* (Option C), *Hobby Hack & Free Official `/data/` Assets*, *Beginner 101 Q&A* (Option B), and *Fandom Roadmap Debate*.

---

## 2. Thai TTS Phonetic Dictionary (`th-TH-NiwatNeural`)
Write the middle column in `voice_text` (audio) and the right column in `caption` / invideo on-screen text:

| Term | TTS Audio (`voice_text`) | On-Screen / SRT (`caption`) |
| :--- | :--- | :--- |
| `Gundam Assemble` | กันดั้ม แอสเซมเบิล | `Gundam Assemble` |
| `ST01` / `PA01` / `DX01` | เอสทีศูนย์หนึ่ง / พีเอศูนย์หนึ่ง / ดีเอ็กซ์ศูนย์หนึ่ง | `ST01` / `PA01` / `DX01` |
| `EX01` / `EX02` | อีเอ็กซ์ศูนย์หนึ่ง / อีเอ็กซ์ศูนย์สอง | `EX01` / `EX02` |
| `Warhammer` | วอร์แฮมเมอร์ | `Warhammer` |
| `D10` | เต๋าดีสิบ *(or ลูกเต๋าสิบหน้า)* | `D10` |
| `Timeline` | ไทม์ไลน์ | `Timeline` |
| `Fracture` | แฟร็กเจอร์ | `Fracture` |
| `Char's Zaku II` | แซ็คทูของชาร์ *(or แซ็คชาร์)* | `Char's Zaku II` |
| `Gundam Vidar` | กันดั้มวิดาร์ | `Gundam Vidar` |
| `Barbatos Lupus Rex` | บาร์บาทอสลูปัสเร็กซ์ | `Barbatos Lupus Rex` |
| `Wing Gundam Zero` | วิงกันดั้มซีโร่ | `Wing Gundam Zero` |

---

## 3. Optional / Fallback: Canva MCP Working Conventions (Static Covers & Templates Only)
> **Primary Video Timeline Tool:** Use **invideo MCP** (see `SKILL.md` Phases 4–5 and [overlay-safe-zones-and-design.md](./overlay-safe-zones-and-design.md#4-invideo-implementation-recipe-verified-10801920)) for all animated `1080×1920` overlays, multitrack timelines, audio mixing, and `1080p` MP4 exports. Use Canva MCP below only when generating optional static covers/thumbnails or static fallback graphics.

- **Workspace Folder:** `Gundam Assemble` (`folder_id: FAHc2vS7zBI`, URL: `https://www.canva.com/folder/FAHc2vS7zBI`).
- **9:16 Vertical Format:** Use `create-design` with `format: "Instagram Story"` (`1080×1920`). Do not request "video" in `create-design` (it does not support video designs).
- **Uploading Local Images:** Always use `curl.exe -X POST -H "Content-Type: application/octet-stream" --data-binary @file.jpg "<uploadUrl>"`. Do NOT use Python `urllib` (Cloudflare returns HTTP 403 on `Python-urllib` User-Agent). Remember each `create-upload-url` is single-use.
- **Thai Typo Audit Mandatory:** Always inspect `design_content` text regions and exported PNG thumbnails for Canva AI Thai tone-mark errors (common: `จิ้ว`→`จิ๋ว`, `กันดิ้ม`→`กันดั้ม`, `กล่องเตียว`→`กล่องเดียว`) and patch via `find_and_replace_text` before Gate 4 preview.
- **Safe Zones & Editorial Overlays:** All Canva pages and custom HTML/FFmpeg overlays MUST follow [overlay-safe-zones-and-design.md](./overlay-safe-zones-and-design.md) (`Band 1: Y 290–465 px`, `Band 2: Y 470–1080 px` clear hero stage, `Band 3: Y 1090–1330 px`, `X: 80–880 px`; modern Thai fonts `Kanit`/`Prompt`/`IBM Plex Sans Thai`; borderless upper hooks + at most 1 frosted pill; zero raw Windows color emojis).
- **Why invideo MCP Replaced Canva MCP for Video:**
  - Canva's `edit-design` API cannot modify page durations, animations, transitions, or attach audio tracks.
  - Canva's `create-upload-url` endpoint rejects `.mp4` files (`Unsupported file format MP4`).
  - Therefore: use **invideo MCP** for live multitrack `1080×1920` Reel assembly and export (or `scripts/render_reel.py` as an offline FFmpeg fallback), and reserve Canva MCP for optional static covers/thumbnails.

---

## 4. Proven 6-Scene "Unit Review Reel" Pattern (Thai TikTok & YouTube Shorts)

Synthesized from high-performing Thai gaming/TCG *"รีวิวตัวละคร / ควรปั้นไหม / จัดทีมใน 1 นาที"* Reels and global Warhammer / Kill Team / Gundam Assemble *"60-Second Unit Review"* Shorts (~42–48s total):

> **Default Solo-Cast Rule:** Scenes **1, 2, 3, 4, and 6** default strictly to the **Solo Hero Miniature + tabletop props** (`TE01` terrain, `GM01/GM02` hex map, `20 mm` D10 dice, `TO01/TO02` tokens, Tactics cards). Reserve multi-unit shots for **Scene 5 (`🤝 3-Unit Team Comp`)**, unless a specific matchup/lore unit is explicitly named in that scene's spoken VO and approved in the **Gate 2 HTML Storyline Review**.

| Scene | Time | Beat Name | Why It Works (Retention & SEO) | Visual / Cast Standard |
| :-: | :-: | :--- | :--- | :--- |
| **1** | `0:00–0:04` | **SEO Verdict Hook** | Speaks & displays **`Gundam Assemble` + `[Unit Name]`** in Frame 1 (Short-Form SEO) and opens a curiosity loop (*"เก่งจริงไหม หรือแค่ตัวบางหลอกดาว?"*). | **Solo Hero Mini** on hex map + `TE01` terrain + clean borderless upper hook (`Y: 290–465`). |
| **2** | `0:04–0:15` | **Identity & The Flex** | Shows **why the unit is scary/fun FIRST** (role, VP/TL, and 1 signature combo) before mentioning weaknesses so excitement peaks early. | **Solo Hero Mini** + hobbyist hand sliding hex base / rolling `20 mm` D10 dice + compact frosted combo pill (`Y: 1090–1330`). |
| **3** | `0:15–0:23` | **🟢 Pros vs 🔴 Cons** | Visual green/red split builds immediate trust (*ติเพื่อให้อวยเนียน*) and is scannable on mute. | **Solo Hero Mini** macro + `TO01` Energy/Damage tokens + D10 die + clean 2-line Pros/Cons pill. |
| **4** | `0:23–0:32` | **🃏 Must-Have Tactics Cards** | Practical deck-building value that drives **Saves** (Signature Card + 1–2 neutral `ST01` synergy cards). | **Solo Hero Mini** beside fanned `63×88 mm` sleeved Tactics cards + crisp card callout pill. |
| **5** | `0:32–0:40` | **🤝 3-Unit Team Comp** | Concrete 3-slot lineup (`ST01`-only beginner team + 1 expansion upgrade path) so viewers know exactly how to play it tonight. | **Exact 3 spoken teammate minis** in triangle formation on hex board + 3-slot team strip. |
| **6** | `0:40–0:46` | **🏆 Verdict Stamp + Next-EP CTA** | Closes the opening curiosity loop with a bold Tier Verdict (`S-TIER` / `A-TIER` / `NICHE`) + comment debate / next-unit vote. | **Solo Hero Mini** dramatic spotlight + sleek Verdict Stamp (`S-TIER`) + vote CTA. |

### Fast-Track 32–38s Unit Review Variant (`~105–130` Thai words, 4–5 Tight Beats)
Benchmarked from `@TheGameRoomStudio` (`31–36s` unit Shorts): when speed and completion rate matter more than a full 22 VP squad walkthrough, skip filler transitions (*"มาดูสแตตกับสกิลกันครับ"*) and compress into 4–5 tight beats:
1. `0:00–0:03` **Series Opener Hook** (`รีวิวยูนิต` + Unit Name + Role/Fantasy hook; **Solo Hero Mini**).
2. `0:03–0:15` **Role & Signature Combo** (what makes the unit unique on board — e.g., Tank/Bit shield, Sniper High-Ground `hit on 2+`, or Dash-Kick; **Solo Hero Mini + `TE01` / D10**).
3. `0:15–0:26` **Key Command Card + 1 Honest Caveat** (official Bandai Card Spotlight in Band 2 + 1 quick drawback).
4. `0:26–0:36` **Anime Callback / Verdict + Next-EP / Full-Guide Funnel** (optional `bezel_16x9` clip + crisp Verdict & Related Video pointer).

### YouTube Shopping 4-Slot Cross-Sell & Auto-Dubbing Readiness Checklist
- **4-Slot YouTube Shopping Stack:** Tag (1) featured Assemble box (`ST01`/`EX01`/`EX02`), (2) companion or pre-order expansion (`EX02`/`EX03`/`DX01`), (3) high-commission tabletop gear (`10–12%` Matte Sleeves, D10 Dice, Foldable Dice Tray), and (4) **matching HG/FM/MG Gunpla kit** of the hero unit (captures Gunpla builders before they even buy into the tabletop game).
- **YouTube Auto-Dubbing Readiness:** Keep BGM cleanly ducked (`-18` to `-22 dB`) behind crisp Thai VO, and keep exact official English unit/card/skill names in the YouTube title & description so international Gundam viewers discovering auto-dubbed Shorts get accurate terminology.

---

## 5. SEO Verdict Hook Pattern Bank (6 Proven Thai Formulas — Rotate Every EP!)

Every SEO Verdict Hook must combine **2 ingredients in the first 3 seconds**:
1. **Short-Form SEO Keywords (Spoken + On-Screen):** Game name (`Gundam Assemble` / `ST01`) + Exact Unit Name (helps TikTok/YouTube Search index the Reel).
2. **Open Verdict Loop:** A sharp binary question, warning, or plot twist that can only be resolved at Scene 6's `🏆 Verdict Stamp`.

| # | Pattern Name | Thai Formula Template | Best Fit For | Example (`ST01`) |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Hype vs. Reality**<br>*(เก่งจริง หรือหลอกดาว?)* | *"[ชื่อหุ่น] ใน Gundam Assemble เก่งสมคำลือ หรือแค่ [ข้อกังวล]? สรุปใน 45 วิ!"* | Famous / hyped units (`Char's Zaku II`, `Wing Zero`, `Unicorn`) | *"Char's Zaku II ใน Gundam Assemble เก่งสมคำลือ หรือแค่ตัวบางหลอกดาว? สรุปจบใน 45 วิ!"* |
| **2** | **Worth-a-Slot / Should-Play**<br>*(น่าใส่ทีม หรือวางบนชั้น?)* | *"เปิดกล่อง ST01 แล้ว — [ชื่อหุ่น] น่าเอาลงทีม หรือควรวางไว้บนชั้น?"* | Classic / starter units viewers wonder whether to bench (`RX-78-2`) | *"เปิดกล่อง ST01 แล้ว RX-78-2 น่าเอาลงทีม หรือควรวางไว้บนชั้น? มาดูกันใน 45 วิ!"* |
| **3** | **Underrated Sleeper**<br>*(ตัวที่คนมองข้าม / ม้ามืด!)* | *"หลายคนมองข้าม [ชื่อหุ่น] ในกล่อง ST01… แต่รู้ไหมว่าจริงๆ ตัวนี้ [จุดโหดซ่อนอยู่]!"* | Non-protagonist / underrated gems (`Vidar`, `Epyon`, `Torohachi`) | *"หลายคนมองข้าม Gundam Vidar ในกล่อง ST01… แต่รู้ไหมว่าตัวนี้ดันเก่งติด S-Tier ไวสุดในกล่อง!"* |
| **4** | **Warning / Mistake**<br>*(อย่าเพิ่งเล่น ถ้ายังไม่รู้!)* | *"อย่าเพิ่งหยิบ [ชื่อหุ่น] ลงสนาม Gundam Assemble ถ้ายังไม่รู้ [ทริค/จุดตาย] นี้!"* | High-skill, risky, or errata units (`Barbatos`, `Epyon`) | *"อย่าเพิ่งหยิบ Barbatos Lupus Rex ลงสนาม Gundam Assemble ถ้ายังไม่รู้ทริคตีตัวเองให้เลือดลด!"* |
| **5** | **VP Cost / Value Check**<br>*(คุ้มค่าแต้ม X VP ไหม?)* | *"จ่าย [X] VP ให้ [ชื่อหุ่น] ใน Gundam Assemble คุ้มจริง หรือหนักทีมเกินไป?"* | Expensive `9–10 VP` aces (`Barbatos`, `Wing Zero`, `Aerial`) or cheap `5–7 VP` steals | *"จ่ายตั้ง 10 VP ให้ Barbatos Lupus Rex ใน Gundam Assemble คุ้มจริง หรือหนักทีมเกินไป?"* |
| **6** | **Big-Number Power Proof**<br>*(ทำไมทอยได้ X เต๋า?!)* | *"ทำไม [ชื่อหุ่น] ใน Gundam Assemble ถึง [ยิงล้าง X ช่อง / ทอย X เต๋า] ในเทิร์นเดียว?"* | Explosive AoE / burst units (`Wing Zero EW`, `Epyon`, `RX-78-2 Epic Shot`) | *"ทำไม Wing Zero EW ใน Gundam Assemble ถึงยิงล้างบอร์ด 9 ช่องด้วย 12 เต๋าได้ในเทิร์นเดียว?"* |
| **7** | **Roast-Then-Price-Flip**<br>*(บ่นก่อน… แต่ราคานี้ยอม!)* | *"[บ่นข้อเสียจริง 1 อย่าง]… แต่ทั้งหมดที่บ่นมาเป็นโมฆะ เพราะกล่องนี้แค่ [ราคา] บาท!"* | Game overviews, value comparisons, starter/expansion value checks (`YcKUFP7OFS8` style) | *"โทเค็นกระดาษเยอะจนก๊อกแก๊ก… แต่ทั้งหมดที่บ่นมาเป็นโมฆะ เพราะกล่องนี้แค่ 1,100 บาท!"* |
| **8** | **Anime Fantasy / Meme Callback**<br>*(สกิลหลุดมาจากอนิเมะ!)* | *"ถ้าชอบ [ฉาก/มีมในอนิเมะ] ของ [ชื่อหุ่น]… ใน Gundam Assemble มันทำได้จริงด้วยสกิล [ชื่อสกิล]!"* | Iconic anime-faithful units (`Aerial` Bits, `Char` 3× Speed, `Barbatos` Limiter Off) | *"ถ้าชอบฉากบิทป้องกันเพื่อนของ Aerial ในภาคแม่มด… ใน Gundam Assemble มันแทงค์ให้เพื่อนได้จริง!"* |

> **Rotation Rule:** Never use the same Hook Pattern two episodes in a row (e.g., EP 02 `Char's Zaku II` = Pattern #1 → EP 03 `Vidar` = Pattern #3 → EP 04 `Barbatos` = Pattern #4 or #5 → EP 05 `Wing Zero` = Pattern #6 → EP 06 `Epyon` = Pattern #3/#4 → EP 07 `RX-78-2` = Pattern #2 → Value/Game Reels = Pattern #7/#8).
