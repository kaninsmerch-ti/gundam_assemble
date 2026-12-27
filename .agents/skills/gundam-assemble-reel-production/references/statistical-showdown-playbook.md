# Statistical Showdown Short-Form Playbook (`1080×1920`, `30 fps`)

Quantified reference benchmark synthesized from frame-by-frame teardown of **`@mathhammershowdowntv` (`HZCWxaT2C1w`, `28s`, Warhammer 40k *Mathhammer Showdown*)** and high-retention vertical gaming data-visualization research — adapted for **Thai *Gundam Assemble* Shorts/Reels (`@tk.tabletop`)**.

> **Core Principle — Minimize Cognitive Load, Maximize Escalation:**
> Viewers on mobile Shorts scan rather than read. Lock **one visual anchor** across every scenario, update **one variable at a time**, trigger a visual change every **`1.5–2.5s`**, and render **100% of Thai text via HarfBuzz/Chromium or FFmpeg `libass`** (**ZERO Pillow `draw.text()`**).

---

## Pillar 1 — Typography & Font Size Matrix (`1080×1920` Optical Sizing)

Measured from `HZCWxaT2C1w` (Latin bold geometric sans) and optically calibrated for **Thai (`Kanit ExtraBold` / `Kanit Bold` / `Prompt SemiBold`)**, where above-vowels (`ิ ี ึ ื ั`), tone marks (`่ ้ ๊ ๋`), and below-vowels (`ุ ู`) occupy ~25–30% of the em-square height:

| Element Role | Reference Latin Size (`HZCWxaT2C1w`) | Thai Target (`1080×1920` CSS px) | Font Face (`assets/fonts/`) | Styling & Contrast |
| :--- | :---: | :---: | :--- | :--- |
| **Massive `VS` Splash (`S01`)** | `220–260 px` | **`180–200 px`** | `Kanit ExtraBold` | Gold `#ECCB69`, `12 px` `#08080A` outer stroke + deep drop shadow |
| **Modal Verdict `%` (`11.0%`)** | `110–130 px` | **`86–96 px`** | `Kanit ExtraBold` | Gold `#ECCB69` (or muted `#94A3B8` on `0%`); centered left of copy |
| **Unit Name (`S01` VS Slash)** | `68–84 px` | **`56–66 px`** | `Kanit ExtraBold` | Pure White `#FFFFFF`, subtle shadow, crisp uppercase EN + short Thai sub |
| **`-4°` Tilted Climax Stamp** | `82–96 px` | **`56–68 px`** | `Kanit ExtraBold` | Jet black `#08080A` on solid `#ECCB69` gold gradient ribbon |
| **Persistent 2-Line Question** | `64–72 px` | **`48–54 px`** | `Kanit ExtraBold` | **Borderless** left-aligned: Line 1 White `#FFFFFF`, Line 2 Gold `#ECCB69` |
| **Bar Chart / KPI Readout** | `48–58 px` | **`44–48 px`** | `Kanit ExtraBold` | Color-coded (`#38BDF8` / `#60A5FA` / `#FB923C` / `#ECCB69`) |
| **Target Name & HP Readout** | `36–40 px` | **`31–35 px`** | `Kanit ExtraBold` | Target `#FFFFFF` + VP tag `#ECCB69`; `XX/12 HP` `#ECCB69` → `#EF4444` at `0` |
| **Scenario & Dice Pills** | `32–36 px` | **`27–30 px`** | `Kanit ExtraBold` | Solid `#ECCB69` left pill vs. outlined `#ECCB69` right pill |
| **Spec Line & Reality Bullets** | `28–32 px` | **`26–28 px` *(hard floor)*** | `Prompt SemiBold` | Soft silver `#CBD5E1` / crisp white `#FFFFFF` — **never `< 26 px`** |
| **Compact Brand Tag (`EP XX`)** | `22–26 px` | **`22–25 px`** *(non-critical cue)* | `Kanit Bold` | Skewed `-12°` gold-outlined tag in optional top brand bar |
| **D10 Outcome Tile Value** | `38–44 px` | **`36–40 px`** (`MISS`: `20–24 px`) | `Kanit ExtraBold` | `92×92 px` rounded tile; micro sub-tag (`HIT`/`CRIT`/`FRAC`) `15–18 px` |

### Color & Hierarchy Rules
- **Obsidian Arena Base:** `#08080A` (gradient to `#120D0A`) so bright gold `#ECCB69` and white `#FFFFFF` hit extreme contrast without muddy boxes or heavy opaque gray scrims.
- **One Accent Per Emphasis Role:** `#ECCB69` Gold = key question / `CRIT` / peak verdict; `#6DC17E` Emerald = remaining HP; `#4A1414` Dark Crimson = lost HP (`#EF4444` text at `0 HP`); `#38BDF8` Cyan = normal `HIT` / ally highlight; `#F97316` Orange = `FRACTURE (+3)` bonus.
- **Borderless Headlines Only:** Never wrap the persistent 2-line question header inside a rectangle box. Let high-contrast drop shadows sit straight on the obsidian canvas.
- **Strict Shaper Rule:** Render all Thai overlays via **Edge-headless Chromium (`@font-face`)** or **FFmpeg `libass` (`HarfBuzz-ng`)**. Never use Windows Pillow `draw.text()`.

---

## Pillar 2 — Animation Timing, Easing & Visual-Reset Cadence (`30 fps`)

| Element / Action | Duration | Easing / Pattern | Purpose |
| :--- | :---: | :--- | :--- |
| **Frame-0 `VS` Hook (`S01`)** | **`0 ms`** *(instant)* | `opacity: 1.0` at Frame `0` | Prevents first-second swipe-away; never fade in from black |
| **Card / Teaser / Modal Pop** | **`150–220 ms`** (`5–7 f`) | Slide-up `14–22 px` + cubic ease-out fade | Snappy modern feel without sluggish PowerPoint lag (`<= 300 ms`) |
| **D10 Outcome Tile Stagger** | **`80–120 ms` / tile** | Left-to-right pop synced to HP segment drop | Turns abstract math into a visceral "watching the roll" sequence |
| **Progress / Comparison Bar Wipe** | **`600–900 ms`** | Cubic ease-out left-to-right mask (`render_bar_strip_ffmpeg`) | Lets viewers track growth (`24.5% → 41.1% → 42.7%`) in sync with VO |
| **`-4°` Climax Stamp Slam** | **`120–160 ms`** (`4–5 f`) | Fast ease-out entrance + slight vertical settle | Pattern-interrupt payoff right when HP hits `0/XX` |
| **Visual-Reset Cadence** | **Every `1.5–2.5 s`** | New scenario, tile row, bar wipe, modal, or cutout pop | Resets viewer attention clock across a `28–38s` Short |

### Engineering Guardrails (Zero Bugs / Zero Ghosting)
1. **Clean Multi-Beat FFmpeg `concat` Rule:** In multi-scenario scenes (`S03`, `S04`), render **each scenario beat as its own clean sub-MP4** and concatenate with FFmpeg `concat` — never pile overlapping `enable=between(...)` layers onto one timeline where old pills, tiles, or HP counts can ghost or bleed through.
2. **Fast Bar-Strip Helper:** Generate solid rounded progress bars using FFmpeg `lavfi` + `geq` (`render_bar_strip_ffmpeg`) rather than tiny `< 100 px` Edge-headless windows (avoids headless-browser timeouts).
3. **Arithmetic Parity Rule (HARD CHECK):** Whenever displaying illustrative D10 outcome tiles alongside a segmented HP bar, **the sum of damage shown on the tiles MUST equal the exact HP dropped on the bar** (`HP_after = max(0, HP_max - sum(tile_dmg))`). Example: `11d + Fracture (+3)` showing 8 Hits (`-1`), 1 Crit (`-3`), 2 Misses, and `+3 FRAC` = `14` dmg → `0/12 HP`.
4. **No Ping-Pong:** Every bar wipe, tile entrance, and stamp slam plays forward once and holds cleanly.

---

## Pillar 3 — Visual Effects & Micro-SFX Layering Blueprint

### A. Visual Effects (6 Restraint-First Polish Layers)
1. **Theatre Spotlight Arena (`S02–S05`):** Deep obsidian `#08080A` vignette with subtle vertical dark-gold beams (`rgba(236,203,105,0.045–0.08)`) and warm radial floor glow behind the bottom miniature cutouts (`amber/gold` left for hero, `crimson` right for target).
2. **Ambient Gold Dust Motes:** Scattered `2–5 px` glowing `#ECCB69` particles (`opacity 0.30–0.55`) preventing the dark canvas from feeling flat or static.
3. **Diagonal Energy Slash (`S01`):** Opposing top/bottom gradients split by a `-10°` glowing `#ECCB69` divider line and subtle speed lines behind the massive `VS` badge.
4. **Color-Coded State Feedback:** Real-time HP bar segment transitions (`#6DC17E` emerald → `#4A1414` dark crimson; `#EF4444` red text at `0/XX HP`) and distinct tile borders (`#38BDF8` Hit / `#ECCB69` Crit / `#F97316` Fracture / `#475569` Miss).
5. **KO Defeated Cutout Swap:** When target HP hits `0/XX`, instantly swap the right-side miniature cutout from full color to **`0%` saturation + `45%` brightness greyscale**, while keeping the hero miniature vibrant full color (creates an instant visual victory read even on mute).
6. **Climax Dimming Scrim (`rgba(5,5,8,0.68)`):** Dims the background HUD grid and spent tiles right behind the `-4°` tilted gold ribbon (`75.2% โอกาสยิงดับ!`) while keeping the victorious hero & defeated greyscale target legible below.

### B. Micro-SFX & Audio Mix Targets
| Cue | SFX Character | Duration | Target Level |
| :--- | :--- | :---: | :---: |
| **D10 Tile Pop (`HIT` / `MISS`)** | Crisp mechanical click / wooden die tap | `30–60 ms` | `-16 dB` |
| **High-Value Tile (`CRIT -3` / `FRAC +3`)** | Bright metallic ping / short chime | `80–120 ms` | `-13 dB` |
| **Scenario / Pill Swap** | Tight filtered air whoosh | `80–140 ms` | `-16 dB` |
| **KO (`0 HP`) & `-4°` Climax Stamp** | Punchy low bass thud / soft cinematic hit | `150–250 ms` | `-11 dB` |
| **Background Music (BGM)** | Dark analytical lo-fi / subtle synth pulse | Continuous | **`-18` to `-22 dB`** under VO |
| **Master Mix** | Thai VO clear & punchy | Full runtime | **`-14` to `-15 LUFS`** (`max_volume < -0.3 dB`) |

> **Sound-Off Resilience:** Every SFX reinforces an already readable visual change — the Short must remain **100% understandable on mute**.

---

## Pillar 4 — Layout & Positioning (`HZCWxaT2C1w` Raw vs. Cross-Platform Safe `1080×1920`)

| Visual Zone | Raw `HZCWxaT2C1w` (% Height) | Our Safe-Zone Adaptation (`1080×1920` px) | Why We Shifted |
| :--- | :--- | :--- | :--- |
| **Brand Bar + EP Tag** | `Y: 2–5%` (`38–96 px`) | **`Y: 210–262 px`**, `X: 60–885 px` *(optional non-critical cue)* | Clears YT/TikTok/IG top status icons & IG `3:4` crop |
| **2-Line Question Header** | `Y: 9–18%` (`173–346 px`) | **`Y: 290–422 px`**, `X: 60–885 px` | Clears IG `4:5` top crop (`285 px`) & YT Shorts header (`288 px`) |
| **Scenario Pill + Dice Pill + Spec** | `Y: 22–28%` (`422–538 px`) | **`Y: 444–545 px`**, `X: 60–885 px` | Clears YT Shorts `192 px` right rail (`X >= 888 px`) |
| **Target Name + Segmented HP Bar** | `Y: 30–37%` (`576–710 px`) | **`Y: 564–684 px`**, `X: 60–885 px` | **Zero-Jump Anchor** — identical coordinates across `S03` & `S04` |
| **Simulation Arena (Tiles / Bars / Modal / `-4°` Stamp)** | `Y: 38–64%` (`730–1229 px`) | **`Y: 706–1245 px`**, `X: 60–885 px` | All numbers/verdicts stay above native bottom captions (`1330+`) |
| **Bottom Miniature Cutout Stage** | `Y: 74–98%` (`1421–1882 px`) | **`Y: 1320–1880 px`**, `X: 0–1080 px` *(visual only!)* | **ZERO text/numbers here** — pure visual flavor so platform UI never hides stats |

> **Zero-Jump Cognitive Anchor Rule:** Keep the 2-line Question Header, Scenario/Dice Pill row, and 12-segment HP bar at **identical `X`/`Y` coordinates** across every scenario beat so viewers instantly notice *what changed* (more allies, more dice, lower HP) without re-scanning the screen.

### Studio Miniature Cutout Extraction Rule
- Always extract official white-background Bandai photos via `scripts/extract_miniature_cutouts.py` using **4-connected edge BFS flood-fill** (`remove_interior_holes=False` for white-armored units like `RX-78-2` so interior armor stays solid; `True` only for non-white units like `Char's Zaku II`, `Epyon`, `Vidar`) + watermark paint-out + `1 px` edge de-fringing.
- Inspect `qa_cutouts_dark.png` on obsidian `#08080A` to verify **zero eaten white armor, zero white halos, and zero copyright text**.

---

## Pillar 5 — Storytelling & Pacing Structure (`28–38s` 5-Act Escalating Showdown Arc)

Designed for **`AVD > 100%` (rewatches & saves)** on data-backed tabletop Shorts:

| Act | Timing | Scene Role | Narrative Beat & Rule |
| :-: | :---: | :--- | :--- |
| **Act 0** | `0:00–0:03.5` | **`S01` Binary VS Hook** | Ask a single high-stakes yes/no or `%` question (*"คอมโบ Epic Shot ของ RX-78-2 ยิง Char's Zaku II ดับกี่ %?!"*) with zero preamble or channel intro. |
| **Act 1** | `0:03.5–0:09` | **`S02` 1-Rule Combo Setup** | State **only** the core combo rule driving the math (e.g., *"`Range 3` เพื่อนยืนใกล้ +2 เต๋า/ตัว → 11 เต๋า"*). Do NOT detour into unrelated rules, HP/VP lectures, or unit-name lists. |
| **Act 2** | `0:09–0:18` | **`S03` Rule-of-Three Escalation** | Step through 3 escalating base scenarios (`0 allies → 1 ally → 2 allies`): fail (`0%`), closer (`0%`), breakthrough (`11.0%` + plain-language reason *"ต้องเข้า ≥10/11 + คริ"*). |
| **Act 3** | `0:18–0:28` | **`S04` Peak Enabler & KO Climax** | Compare boosters/debuffs (`24.5% → 41.1% → 42.7%`) then slam the max-synergy KO (`11d + Fracture = 75.2%`, `0/12 HP`, greyscale defeated target, `-4°` gold stamp + `1-Shield` robustness check `54.4%`). |
| **Act 4** | `0:28–0:36` | **`S05` Honest Reality Check + Loop CTA** | Balance hype with real-play honesty (*"ทำได้จริง แต่เกิดยาก เพราะต้องยืนชิดกัน 2 ตัวในระยะ 3 + เสี่ยงโดน AOE!"*) + open a **comment-to-episode loop** (*"ตอนหน้าอยากดูคอมโบตัวไหน? เมนต์บอกเลย!"* — evergreen, never hardcode episode numbers in spoken VO!). |

### Anti-Patterns (Never Do These in Showdown Shorts)
- **NO Dense Stat Jargon in Spoken Short VO:** Never say `CV`, `ED/TL`, `SD`, or `P(≥8)` in a `35s` Short — translate to plain probabilities (*"โอกาสยิงดับ 11%"*, *"~1 ใน 10 ครั้ง"*), and save `ED/TL`/scatter plots for **`16:9` Long-Form (`6–10 min`)** videos.
- **NO Dragging Past `45s`:** Tighten filler lines until every 2-second window reveals a new scenario, die outcome, or number.
- **NO Unverified Numbers or Illegal Combos:** Every probability MUST come from `scripts/gundam_stats_engine.py` (`n = 100,000`, legal Gundam Assemble rules — e.g., **max 1 Tactics Card per activation**).
- **NO Auto-Inflated Tiers or Unrequested Labels:** Skip `B-TIER` stamps or `"แบบถูกกฎ"` disclaimers when the Short's question is strictly a `%` One-Shot simulation.
- **NO Seamless Comment-Farming Bait:** Ask specific matchup questions (`"ตอนหน้าอยากดูคอมโบตัวไหน?"`) to fuel a recurring **"YOU ASKED"** series flywheel.
