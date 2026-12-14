# Competitor Reverse-Engineering Teardown: The Game Room (`@TheGameRoomStudio`)

**Benchmarked Shorts (Uploaded Dec 11, 2026):**
1. [`c7qOWoCpz84`](https://www.youtube.com/shorts/c7qOWoCpz84) — *รีวิยูนิต Gundam Aerial Gundam Assemble*
2. [`TLnfw1ASF_Y`](https://www.youtube.com/shorts/TLnfw1ASF_Y) — *Gundam Pharact Gundam Assemble Review*
3. [`YcKUFP7OFS8`](https://www.youtube.com/shorts/YcKUFP7OFS8) — *Gundam Assemble Game Review #Gundam*

All three Shorts come from **The Game Room** (`@TheGameRoomStudio`, **361K subscribers**), a major Thai tabletop/hobby channel cross-monetizing *Gundam Assemble* Shorts with **YouTube Shopping (Shopee Affiliate)** and **YouTube Auto-Dubbing**.

---

## 1. Side-by-Side Performance & Anatomy

| Metric / Element | `c7qOWoCpz84` (*Gundam Aerial*) | `TLnfw1ASF_Y` (*Gundam Pharact*) | `YcKUFP7OFS8` (*Game Review*) |
| :--- | :---: | :---: | :---: |
| **Duration** | `0:36` | `0:31` | `0:42` |
| **Views** | `9,425` | `9,246` | **`13,196` (+40%)** |
| **Likes** | `313` | `258` | **`343`** |
| **Comments** | **`16` (5.3× Pharact)** | `3` | `6` |
| **Opening Visual & Brand Kit** | Custom **Lfrith-pink** painted Aerial on dark table + cards; `รีวิวยูนิต / Aerial` + 3D `GUNDAM ASSEMBLE` logo | 3D V-fin split wipe → painted Pharact; `รีวิวยูนิต / Pharact` + 3D `GUNDAM ASSEMBLE` logo | Painted Char's Zaku II on elevated `TE01` pillar + dice tray + 3D `GUNDAM ASSEMBLE` logo |
| **Core Angle** | Tank role (*Bit Stave* + *Challenge* + *Beat Assault* `EX02-T01`) + anime bit-swarm callback | Long-range sniper (*Bits* + Crit free 2-hex move + *Lockdown* + Command combo) + `TE01` high ground | **Roast-then-Price-Flip:** complains about excessive/flimsy paper tokens (`ก๊อกแก๊ก`), then flips *"all complaints void — only 1,100 THB!"* |
| **YouTube Shopping Tags (Shopee)** | 4 tags: `EX02` (1,490฿), `EX01` (1,390฿), **`FM 1/100 Aerial` (2,990฿)**, **`HGWFM 1/144 Aerial` (790฿)** | 5 tags: `EX02` (1,490฿), `EX01` (1,390฿), `HG Expansion` (830฿), `EX10 Pre-order` (1,790฿), `EX02` (1,500฿) | 4 tags: `ST01` (1,800฿), `EX05` (1,600฿), `EX03` (1,500฿), `DX01` (5,950฿) |
| **Auto-Dubbing** | Enabled (multi-language audio) | Enabled | Enabled |
| **Ending / Funnel CTA** | Unit role verdict (*"tank unit"*) | Tactical combo close | Explicit funnel to `12:29` long-form review on channel |

---

## 2. Seven Proven Pros Applied to Our Project

1. **Repeatable 2-Line Series Brand Opener (`รีวิวยูนิต` Eyebrow + Unit Name):**
   - Cyan eyebrow (`#38BDF8`, e.g., `รีวิวยูนิต` or `UNIT REVIEW`) stacked directly over a bold accent Unit Name (`#F5B841` / `#FF5A52`) creates instant series recognition across consecutive Shorts.
   - *Our safe-zone upgrade:* Placed strictly inside **Band 1** (`Y: 290–465 px`, `X: 80–880 px`), never in the top-left `Y: 30 px` danger zone.
2. **Tight 31–38s Fast-Track Pacing (`~105–130` Thai words):**
   - Skips throat-clearing transitions (*"มาดูสแตตกับสกิลกันครับ"*) and jumps directly from Hook → Signature Role/Combo → Card Synergy / Caveat → Verdict.
   - Added as **Fast-Track Unit Review Mode** alongside our 6-Scene Deep Dive (`38–46s`).
3. **Anime Lore / Meme Callback + 16:9 Mecha Tech-Grid Bezel (`fit_mode: "bezel_16x9"`):**
   - Aerial ended with a `16:9` anime clip framed inside a **teal mecha tech-grid bezel with corner brackets** (`Y: 472–1080` in our Band 2), avoiding ugly black bars while keeping viewers hooked on anime nostalgia.
   - Implemented in [`generate_mecha_bezel.py`](.agents/skills/gundam-assemble-reel-production/scripts/generate_mecha_bezel.py) → [`assets/overlays/mecha-tech-bezel-9x16.png`](assets/overlays/mecha-tech-bezel-9x16.png) and [`render_reel.py`](.agents/skills/gundam-assemble-reel-production/scripts/render_reel.py).
4. **Custom Paint / Visual Signature Comment Magnet:**
   - At equal views (`~9.3K`), the **custom Lfrith-pink Aerial** drew **`5.3×` more comments** (`16` vs `3`) than standard Pharact because hobbyists stopped to compliment or joke about the palette.
5. **Roast-Then-Price-Flip Format + Comment-Mined Thai Pain Points:**
   - Leading with an honest complaint (*"โทเค็นกระดาษเยอะและก๊อกแก๊ก"*) before flipping with **`1,100 THB`** vs. Warhammer 40k drove **+40% views** (`13.2K`) and the highest-liked comment debate (`7 likes`).
6. **YouTube Shopping 4-Slot Cross-Sell Stack (Incl. Matching Gunpla Kits) + Auto-Dubbing Readiness:**
   - Tagging **matching HG/FM Gunpla kits** (`790–2,990 THB`) alongside *Gundam Assemble* boxes (`ST01`/`EX01`/`EX02`) monetizes Gunpla builders even if they aren't ready for the wargame yet.
   - Keeping `-18` to `-22 dB` BGM ducking and clean official English unit/skill names in titles & descriptions prepares videos cleanly for **YouTube Auto-Dubbing**.
7. **Spatial Tabletop Shot Archetypes (`TE01` High Ground + Live 2-Player Board):**
   - Elevated `TE01` hex pillar shots and high-angle 2-player full-board shots communicate vertical terrain advantage and table footprint at a glance—documented as **Template C** & **Template D** in [`miniature-visual-references.md`](.agents/skills/gundam-assemble-reel-production/references/miniature-visual-references.md) under full `AGENTS.md` Rigid-Statue Pose-Lock.

---

## 3. Four Competitor Gaps We Beat (Our Unfair Advantage)

| Competitor Gap Observed | Why It Hurts Them | Our Existing / Upgraded Moat |
| :--- | :--- | :--- |
| **Zero burned-in Thai captions** | YouTube's auto-CC box collides directly with YouTube Shopping's bottom-left `"View products"` pill (`Y > 1340`). | Dynamic `libass` Thai captions (`soft_typewriter` / `SubBox` at `pos(480, 1215)`) sit 100% clear above bottom UI and drive mute-viewer retention. |
| **Factual slips (`EX01` vs `EX02`)** | Pharact VO said *"Expansion 01"* while showing `EX02` box — immediately called out in comments. | Mandatory `database/master_database.json` verification + `social-reel-qa` check catches wrong set/stat/card names before rendering. |
| **Minimal descriptions (`.`, `G`, `#CapCut`) & zero pinned comments** | Leaves YouTube Search SEO, set specs, and squad cheat sheets completely untapped. | SEO-indexed titles/descriptions + structured **Pinned Comment Cheat Sheets** (exact VP/HP/TL + cards + 22 VP squad) to maximize **Saves**. |
| **Tilted handheld card B-roll** | Card text is partially cropped/glare-lit on mobile screens. | Clean **Band 2 Official Bandai Card Spotlights** (`495 px` hero + `360 px` tucked side cards) synced to audio beats. |

---

## 4. Three Comment-Mined Viral Reel Concepts (Ready for Gate 1)

1. **"1,100 บาท ถูกจริง หรือแค่ถูกกว่า Warhammer 40k?!"** *(Roast-Then-Price-Flip — Pattern #7)*
   - **Insight:** Mined from `YcKUFP7OFS8` top comments (`1100 คือได้ยินราคาแล้วใจสั่น`, `ถูกถ้าเทียบกับ 40k`).
   - **Angle:** Candid cost-per-model & hidden-cost breakdown (`ST01` ~1,100–1,400 THB vs Warhammer starter kits + paint + tape measure) + honest caveats.
2. **"แก้ปัญหาโทเค็นกระดาษก๊อกแก๊กใน Gundam Assemble (ใช้เต๋า D10 + แอปแทน!)"** *(Hobby Hack + High-Commission Add-On)*
   - **Insight:** Mined directly from `YcKUFP7OFS8` VO critique (*"โทเค็นกระดาษเยอะและก๊อกแก๊ก"*).
   - **Angle:** Practical 30s desk upgrade swapping fiddly cardboard counters for color-coded **20 mm D10 dice** + **PU Leather Hex Dice Tray** (`12%` affiliate commission) + sleeve protection.
3. **"หาคนเล่น Gundam Assemble ยาก? วิธีป้ายยาเพื่อนสายกันพลา/บอร์ดเกมมาลองใน 15 นาที"** *(Community Pain-Point Solver)*
   - **Insight:** Mined from `YcKUFP7OFS8` comment (*"เสียอย่างเดียวหาคนเล่นด้วยยากมาก"*).
   - **Angle:** How to pitch and run a fast 15-minute 2v2 starter skirmish out of one `ST01` box so Gunpla or board-game friends get hooked on turn 1.

---

## 5. Files Upgraded in This Pass

| File | Upgrade Applied |
| :--- | :--- |
| [`01-strategy-and-roadmap.md`](01-strategy-and-roadmap.md) | Added 4-Slot YouTube Shopping Cross-Sell Stack (incl. Gunpla kits), Auto-Dubbing readiness, and Series/Long-Form Funnel CTA. |
| [`04-affiliate-and-content-tracker.csv`](04-affiliate-and-content-tracker.csv) | Added cross-sell Gunpla kits (`HG-VIDAR`, `HG-CHAR-ZAKU`, `HG-AERIAL`, `HG-BARBATOS`) and expansion pre-orders (`EX03`, `EX05`). |
| [`07-viral-reverse-engineering-blueprint.md`](07-viral-reverse-engineering-blueprint.md) | Added `@TheGameRoomStudio` Thai competitor benchmark + 3 comment-mined viral concepts. |
| [`11-thai-market-tiktok-youtube-research.md`](11-thai-market-tiktok-youtube-research.md) | Benchmarked The Game Room (`361K subs`) in Section 1 creator table. |
| [`.agents/skills/gundam-assemble-reel-production/SKILL.md`](.agents/skills/gundam-assemble-reel-production/SKILL.md) | Added Fast-Track Unit Review Mode (`32–38s`), Anime Lore / Custom Paint hooks, YT Shopping 4-slot tag checklist, and `bezel_16x9` mode. |
| [`thai-content-and-canva-guide.md`](.agents/skills/gundam-assemble-reel-production/references/thai-content-and-canva-guide.md) | Added Anime/Custom-Paint hooks, Fast-Track Review variant, YT Shopping/Auto-Dub checklist, and Hook Patterns **#7** & **#8**. |
| [`overlay-safe-zones-and-design.md`](.agents/skills/gundam-assemble-reel-production/references/overlay-safe-zones-and-design.md) | Noted YT Shopping `"View products"` bottom-left collision and added **Section 3E** (Series Brand Opener + `bezel_16x9` geometry). |
| [`miniature-visual-references.md`](.agents/skills/gundam-assemble-reel-production/references/miniature-visual-references.md) | Added Flow **Template C** (`TE01` High-Ground Pillar) & **Template D** (Live 2-Player Full-Board Spatial Overview). |
| [`generate_mecha_bezel.py`](.agents/skills/gundam-assemble-reel-production/scripts/generate_mecha_bezel.py) | New `$0` Edge-headless generator for reusable `1080×1920` RGBA `mecha-tech-bezel-9x16.png`. |
| [`render_reel.py`](.agents/skills/gundam-assemble-reel-production/scripts/render_reel.py) | Added per-scene `fit_mode: "bezel_16x9"` + `bezel_png` support while keeping 100% backwards compatibility with `"cover"`. |
