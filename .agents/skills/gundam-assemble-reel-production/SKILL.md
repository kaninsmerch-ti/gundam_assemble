---
name: gundam-assemble-reel-production
description: >-
  End-to-end production workflow for Thai-market Gundam Assemble 9:16 Reels/Shorts
  combining official Bandai data & miniature scale specs, Thai peer-to-peer
  storytelling, interactive HTML Storyline & Cast Review (Gate 2), pose-locked
  Google Flow (Video -> Frames) or real tabletop footage (Gate 3), local edge-tts
  + FFmpeg silencedetect audio prep (PaxaLabs TTS primary, Gemini/edge-tts fallbacks),
  and local $0 Hybrid rendering via FFmpeg
  libass (HarfBuzz .ass animated Thai captions: soft_typewriter, karaoke_highlight,
  read_along, typewriter, rapid_pop, blur_snap, SubBox pill, and SubClimax punch words) +
  Edge-headless PNG overlays (or HyperFrames) at 1080x1920 30fps (Gate 4, $0
  cost). Use whenever the user asks to plan, design, build, or produce a new
  Gundam Assemble Reel or episode (e.g., EP 2, EP 3, meta combo reel, or buyer
  guide).
---

# Gundam Assemble Thai Reel Production (Human-in-the-Loop Workflow)

Produces a complete, broadcast-ready 9:16 vertical Reel (`1080×1920`, `30fps`, pose-locked Google Flow miniature footage or Ken Burns Solo-Hero keyframes, `silencedetect`-synced Thai voiceover, animated `libass` `.ass` Thai captions with `soft_typewriter` / `karaoke_highlight` / `read_along` / `typewriter` / `rapid_pop` / `blur_snap` / `SubBox` pill / `SubClimax` punch words, Edge-headless Band 1/Card overlays, transitions, Micro-SFX, and lo-fi underscore) edited locally for **$0** using Python [render_reel.py](./scripts/render_reel.py) + **FFmpeg (`libass` + `HarfBuzz`)** (with **HyperFrames** and **`invideo` MCP** as optional alternatives).

> **CRITICAL RULE — NEVER SKIP HUMAN-IN-THE-LOOP (HITL) GATES:**
> You **MUST STOP** and get explicit user approval at **each of the 4 HITL gates** (`Gate 1: Concept`, `Gate 2: Script & HTML Storyline Review`, `Gate 3: Images`, `Gate 4: Draft Render / Preview`) before moving to the next phase. Never generate images before the HTML storyline & cast list are approved, never build the final video before images/clips are approved, and never run final export before the Gate 4 preview is approved.

Read [Thai Content, TTS & Canva Reference](./references/thai-content-and-canva-guide.md), [Miniature Visual References](./references/miniature-visual-references.md), [Keyframe Cinematography Playbook](./references/keyframe-cinematography-playbook.md), [Overlay Safe Zones & Editorial Design](./references/overlay-safe-zones-and-design.md), and (for Statistical Showdown Shorts) [Statistical Showdown Playbook](./references/statistical-showdown-playbook.md) before starting Phase 1.

---

## Approved Project Tool Stack

| Production Stage | Primary Tool(s) | Hard Boundaries / Notes |
| :--- | :--- | :--- |
| **Data & Miniature Truth** | `database/master_database.json`, `database/miniature_scale_reference.md`, `assets/miniature-references/` | Read-only source of truth; **never** guess unit stats, card text, or mm scale. |
| **Statistical Simulation & Cutout Tools** | `scripts/gundam_stats_engine.py` (`n=100,000` Monte Carlo), `scripts/extract_miniature_cutouts.py` (4-connected BFS alpha cutout), `scripts/render_ep07_stat_animations.py` pattern | Verified probabilities & halo-free miniature cutouts (`remove_interior_holes=False` on white armor like `RX-78-2`; **ZERO Pillow `draw.text()`**). |
| **Content Ideation, Hooks & Captions** | [viral-short-form-ideas](../viral-short-form-ideas/SKILL.md) + [viral-hooks](../viral-hooks/SKILL.md) + [viral-captions-and-ctas](../viral-captions-and-ctas/SKILL.md) | Upstream MIT frameworks paired with Thai hobby tone ([thai-content-and-canva-guide.md](./references/thai-content-and-canva-guide.md)) and `master_database.json` truth for Gate 1 concepts, 3-second hooks, and SEO captions. |
| **Gate 2 Storyline & Cast Review** | [build_storyline_review.py](./scripts/build_storyline_review.py) → `<ep>-storyline-review.html` | Single-file HTML board with Bandai cast thumbnails, automatic unmentioned-unit alerts, and IG/TikTok/YT safe-zone toggles. |
| **Locked 9:16 Start Keyframes** | `image-generator` subagent (or Google Flow `Mode: Image`) | Strictly grounded in official local Bandai reference images and `scale_specs`. |
| **Pose-Locked Video Footage** | **Google Flow** (`https://flow.google.com` via `browser` subagent: `Video -> Frames`, `Flow Agent: OFF`, `Omni 1.2 Flash 720p`) or user's real desk clips | **NEVER** use invideo AI video generation or Canva for miniature footage (breaks Bandai sculpt/pose-lock). |
| **Thai TTS & Audio Prep** | `scripts/prepare_episode_tts.py` — **PaxaLabs TTS** (`paxa-tts-flash-v2`, default `kluaytod`) primary, **Gemini TTS** (`Fenrir`) secondary, local **`edge-tts`** (`th-TH-NiwatNeural`) `$0` fallback + `imageio_ffmpeg` | Outputs silence-trimmed `-15 LUFS` `.wav` VO + `vo_timings.json`. **Do NOT** spend invideo credits on TTS or `audio.transcript`. |
| **Timeline, Safe-Zone Overlays, Grade & Export (Primary — $0)** | **FFmpeg `libass` (`.ass` + `HarfBuzz` + `fontsdir=assets/fonts`)** + Edge-headless RGBA PNGs (or **`remotion-studio/`** via [gundam-remotion-motion-reel](../gundam-remotion-motion-reel/SKILL.md) for `$0` Full-Color Motion Graphic Reels with `0` Flow credits / **HyperFrames**) + `Kanit-ExtraBold.ttf` & `Prompt-SemiBold.ttf` | **$0 cost, no credit limits.** Styles (`SubLine` `62px`, `SubBox` `58px` pill, `SubClimax` `76px`) + modes (`soft_typewriter`, `karaoke_highlight`, `read_along`, `typewriter`, `rapid_pop`, `blur_snap`, `pop`/`climax`), official card spotlights, zooms, and audio sync locally at `30 fps`. |
| **Full-Color Remotion Motion Reels (`0` Flow Credits)** | [gundam-remotion-motion-reel](../gundam-remotion-motion-reel/SKILL.md) (`remotion-studio/`, `spring()` + `<TransitionSeries>`) | Separate format lane (`~57s` local render) for motion-graphic dossiers/spotlights without Google Flow footage. |
| **Micro-SFX & Beat-Synced Sound Design (Phase 4 Pass)** | [sound-effects](../sound-effects/SKILL.md) (bundled CC0 SFX library + beat/mix pass) | Specialist Phase 4 audio pass only; feed bundled CC0 `.ogg` SFX into `sfx` cues in `render_reel.py` (`-11` to `-16 dB` under `-14.5 LUFS` VO). |
| **Filmed Talking-Head Cutaways (`16:9` + transcript only)** | [motion-broll](../motion-broll/SKILL.md) (Playwright/Chromium one-shape cursor cutaways) | ONLY for filmed talking-head footage with `.srt`/`.vtt`; route all animated Gundam charts, HUDs, and 9:16 Reels to `gundam-remotion-motion-reel` or `gundam-stat-showdown-analysis`. |
| **Pre-Publish Content & Reel QA** | [social-reel-qa](../social-reel-qa/SKILL.md) ([audit_reel_mp4.py](../social-reel-qa/scripts/audit_reel_mp4.py)) + [editorial-qa](../editorial-qa/SKILL.md) | Mandatory detection-only QA pass before **Gate 2** (`script` mode), **Gate 4** (`timeline` mode), and **Final Delivery** (`final` mode). **Zero `BLOCKER`s** allowed. |
| **Optional / Fallback Tools** | Python [render_reel.py](./scripts/render_reel.py) (`imageio_ffmpeg`), **Canva MCP** (`canva_canva:*`), & **invideo MCP** | Use `render_reel.py` for quick static-overlay FFmpeg stitching; **HyperFrames** for custom HTML/CSS/JS springs; Canva **only** for static covers/thumbnails; `invideo` MCP only if credits are available. |

---

## Phase 1 — Research & Concept Pitch (**⛔ HITL GATE 1: Concept**)

1. **Verify Game Facts:** Read relevant units, cards, prices, and official Bandai `/data/` details from `database/master_database.json` (or `units.csv` / `tactics_cards.csv`) and `02-meta-and-rules-cheatsheet.md`. Never guess unit stats, release dates, or card text.
2. **Identify Reel Mode & Rotate Format (`viral-short-form-ideas` + `viral-hooks`):**
   - **General / Beginner Reel Mode:** Use [viral-short-form-ideas](../viral-short-form-ideas/SKILL.md) (content pillars, contrarian takes, comment/community mining, series angles) combined with Thai creator formats in `11-thai-market-tiktok-youtube-research.md` (*Honest Hobby Friend* → *Buyer Warning PSA* → *Live 1-Turn ASMR* → *Hobby Hack & Freebies* → *Beginner 101 Q&A* → *Fandom Debate*).
   - **Statistical Showdown Mode (`28–38s`, 5-Act Escalation — `@tk.tabletop` Data Lab):** Follow [statistical-showdown-playbook.md](./references/statistical-showdown-playbook.md) — binary VS matchup question (`0:00` Frame-0 diagonal splash) → 1-rule combo setup → Rule-of-Three base escalation (`0% → 0% → 11%`) with live segmented HP bar & D10 tiles → booster/KO climax (`0 HP`, greyscale defeated cutout, `-4°` gold stamp) → honest reality check + viewer-request loop. **Zero dense jargon (`CV`, `ED/TL`) in spoken Short VO.**
   - **Unit Spotlight / Unit Review Mode** *(1 Unit per EP)*: Choose between:
     - **Standard 6-Scene Deep Dive (`38–46s`):** Full [thai-content-and-canva-guide.md](./references/thai-content-and-canva-guide.md) Verdict Loop (Hook → Identity + Flex → Pros/Cons → Tactics Cards → 3-Unit Team → Verdict).
     - **Fast-Track Unit Review Mode (`32–38s`, `~105–130` Thai words, 4–5 tight beats):** Skip filler transitions (*"มาดูสแตตกับสกิลกันครับ"*) and move straight from **Hook → Role & Signature Combo → Key Card + Honest Caveat → Verdict / Next-EP Funnel** (modeled on `@TheGameRoomStudio`'s `31–36s` retention pacing).
     - Always **rotate the SEO Verdict Hook pattern** across consecutive episodes (never repeat the exact same opening formula back-to-back!) and confirm Team Component scope (`Box-only + 1 expansion upgrade` vs. `Box-only` vs. `All-sets meta`) and visual style.
3. **Pitch 2–3 Concept Options** (or a multi-EP series roadmap + first-unit selection) to the user, using [viral-hooks](../viral-hooks/SKILL.md) archetypes (3-layer hook: visual + verbal + Frame-0 text) for strong `0–3s` openings, each with:
   - Target audience & Thai format / SEO Verdict Hook pattern
   - 0–3s Hook (relatable feeling, honest question, or SEO Verdict Hook with Game Name + Unit Name — **never** a corporate product announcement)
   - Core message / 1 honest real-player observation (*ติเพื่อให้อวยเนียน*)
   - Soft platform CTA / product tag
4. **⛔ STOP — WAIT FOR USER APPROVAL (Gate 1):** Do not write the full script or generate assets until the user picks/approves the concept.

---

## Phase 2 — Scene-by-Scene Script, Cast Audit & HTML Storyline Review (**⛔ HITL GATE 2: Script & HTML Storyline**)

1. **Enforce the Strict Cast & Subject Focus Law:**
   - **Solo Hero Default (Unit Spotlight / Review Episodes):** Scenes **1, 2, 3, 4, and 6** MUST cast **ONLY the Hero Unit** (`1` miniature on the board + tabletop props such as `TE01` terrain, `GM01/GM02` hex map, `20 mm` D10 dice, `TO01/TO02` tokens, or Tactics cards).
   - **No Unrelated Filler Miniatures:** **NEVER** add unmentioned background/opponent miniatures (e.g., do NOT put Wing Gundam Zero EW in a Char's Zaku II hook) unless that unit is explicitly spoken in that scene's Thai voiceover AND approved in the Gate 2 Cast Audit.
   - **No Contradictory Roles:** Never cast the same supporting unit as an enemy target in one scene and a teammate in another scene unless explicitly approved by the user.
2. Draft a **4–6 scene breakdown** (target runtime: `35–46s` at natural conversational Thai pace):
   - **For Statistical Showdown Shorts (`28–38s`, `$0` Motion-HUD):** Follow the 5-Act Escalating Showdown order in [statistical-showdown-playbook.md](./references/statistical-showdown-playbook.md#pillar-5--storytelling--pacing-structure-2838s-5-act-escalating-showdown-arc) (`S01` Diagonal VS Hook → `S02` 1-Rule Combo Setup → `S03` Rule-of-Three Base Escalation with persistent segmented HP bar & D10 outcome tiles → `S04` Booster/Debuff Bar Wipes → `0 HP` KO + greyscale defeated cutout + `-4°` gold stamp → `S05` Honest Reality Check + evergreen `"ตอนหน้าอยากดูคอมโบตัวไหน?"` CTA). Verify exact **arithmetic parity** (`HP_after = max(0, HP_max - sum(tile_dmg))`) and lock all probabilities from `scripts/gundam_stats_engine.py` before Gate 2.
   - **For Unit Review Reels, use the 6-Scene Verdict Loop order:**
     1. `0:00–0:04` **SEO Verdict Hook** (speak & display `Gundam Assemble` + `[Unit Name]` in Frame 1 + open curiosity question; **Solo Hero mini**)
     2. `0:04–0:15` **Identity & The Flex** (show role, VP/TL & the unit's scariest/funniest combo **FIRST**, before flaws; **Solo Hero mini + dice/tokens**)
     3. `0:15–0:23` **🟢 ข้อดี vs 🔴 ข้อควรระวัง + 🔍 Deep-Analysis Beat** (honest green/red balance + **1 unique analytical insight** from [thai-content-and-canva-guide.md §4B](./references/thai-content-and-canva-guide.md#4b-critical-thinking-tier-rubric--unique-deep-analysis-beat-channel-differentiator) — VP opportunity-cost math, D10/equal-TL odds, exact wording edge case, positioning risk, or cross-box variant comparison — ~`5–8s` punchy takeaway on screen + full breakdown in `<ep>-guide.md` & pinned comment; **Solo Hero mini + tokens/cards**)
     4. `0:23–0:32` **🃏 Tactics Cards คู่ใจ** (Signature Card + 1–2 practical neutral cards from the same box; **Solo Hero mini + cards**)
     5. `0:32–0:40` **🤝 3-Unit Team Component** (complete 3-unit box-only squad + 1 expansion upgrade idea; **Exact 3 spoken teammate minis only**)
     6. `0:40–0:46` **🏆 Critical-Thinking Verdict Stamp (`S-TIER` / `A-TIER` / `B-TIER` / `B+` / `NICHE`) + Next-Unit Vote CTA** (**run the 5-Axis Anti-Tier-Inflation Audit** in [thai-content-and-canva-guide.md §4B](./references/thai-content-and-canva-guide.md#4b-critical-thinking-tier-rubric--unique-deep-analysis-beat-channel-differentiator) before locking the Tier — never auto-inflate every unit in a box to `S/A` — and record a short **Critical-Thinking Tier Justification** block in `<ep>-guide.md`; **NEVER hardcode an episode number like `"EP 07"` in spoken VO, Band 3 captions, or pinned-comment CTAs — always say `"ตอนหน้า"`** so episodes can be published or reordered freely in any sequence; **Solo Hero mini** spotlight)
   - **Spoken Thai VO per scene:** Natural peer-to-peer spoken Thai (casual friend-at-a-hobby-desk tone; phonetic Thai spelling for English Gundam terms in the TTS line). Whenever natural, weave in **1 Anime Lore / Meme Callback** (e.g., *Witch from Mercury* bit swarm, *IBO* Alaya-Vijnana, Char's 3× speed) and highlight **Custom Paint / Visual Signature** details if filming real painted minis (proven to multiply comments).
   - **On-Screen Text & Safe-Zone Placement:** Short, scannable Thai/English headlines and minimal frosted callouts kept strictly inside the universal cross-platform safe bands documented in [overlay-safe-zones-and-design.md](./references/overlay-safe-zones-and-design.md):
     - **Band 1 (Upper Hook / Series Brand Opener):** `Y: 290–465 px`, `X: 80–880 px` (clears IG/TikTok/YT headers AND IG `4:5` Feed / `3:4` Grid crops; supports repeatable `#38BDF8` cyan series eyebrow like `รีวิวยูนิต` over accent Unit Name).
     - **Band 2 (Hero Stage):** `Y: 470–1080 px` (**100% clear** over miniatures; `16:9` / `4:3` clips can use `fit_mode: "bezel_16x9"` to sit cleanly inside `Y: 472–1080`).
     - **Band 3 (Lower-Mid Callout):** `Y: 1090–1330 px`, `X: 80–880 px` (clears bottom captions/baskets and YT Shorts' `192 px` right rail; `<= 1248 px` for strict ad-safe).
     - **Band 3 Caption Display Archetype & 80/20 Emphasis Budget:** Pick one primary display mode for the episode (`soft_typewriter` for smooth `120 ms` progressive reveal with instant Frame-0 first chunk, `karaoke_highlight` for locked-text gold word sweep, `read_along` for rules/combo explainers, `SubBox` pill over bright tabletop mats/cards) and keep `<= 2` lines (`3–6` Thai words/line). Reserve `SubClimax` / `rapid_pop` for **1–2 peak beats per Reel** (`80/20` rule) so viewers stay focused on the miniatures.
   - **Visual & Cast Plan per scene:** Exact list of approved `unit_id`(s) (`cast`), props, and rigid-statue camera motion.
   - **Platform Captions, YT Shopping 4-Slot Stack & Auto-Dubbing (`viral-captions-and-ctas`):** Use [viral-captions-and-ctas](../viral-captions-and-ctas/SKILL.md) to draft SEO-indexed captions, clean hashtags, save/send-oriented CTAs (without engagement-bait penalties), and pinned comments tailored for TikTok, Shopee Video, IG Reels, and YouTube Shorts. For YouTube Shorts, also specify the **4-Slot YouTube Shopping Cross-Sell Tag List** (Assemble box + companion/pre-order box + `10–12%` tabletop gear + **matching HG/FM Gunpla kit**), optional **Related Video / Next-EP Funnel CTA**, and verify clean VO/BGM separation (`-18` to `-22 dB` BGM) + exact official English unit/skill names for **YouTube Auto-Dubbing** readiness.
3. **Generate the Interactive HTML Storyline Review Board:**
   - Save the episode production guide in the workspace root (e.g., `12-ep02-chars-zaku-ii-guide.md`) and write the structured storyline JSON (`canva/Gundam Assemble/<EP>/<ep>-storyline.json`, matching [ep02-storyline-sample.json](./examples/ep02-storyline-sample.json)).
   - Run:
     ```powershell
     python .agents/skills/gundam-assemble-reel-production/scripts/build_storyline_review.py --input "canva/Gundam Assemble/<EP>/<ep>-storyline.json" --output "canva/Gundam Assemble/<EP>/<ep>-storyline-review.html"
     ```
   - Verify the script exits `0`, check that the Cast Audit shows **zero** unapproved/unmentioned miniatures, and run `editorial-qa` + `social-reel-qa` (`script` mode) to verify brief adherence, `master_database.json` stat/card accuracy, **5-Axis Tier Anti-Inflation & Unique Deep-Analysis Beat check**, and natural peer-to-peer Thai spoken rhythm (zero robotic ad phrasing).
4. **⛔ STOP — WAIT FOR USER APPROVAL (Gate 2):** Present the clickable link to `<ep>-storyline-review.html` alongside a concise scene summary so the user can visually verify every scene's **miniature cast thumbnails**, **9:16 safe-zone overlay placement**, and **spoken Thai script** BEFORE spending any credits or generating images, Flow clips, audio, or invideo timelines.

---

## Phase 3 — Visual Assets Sourcing / Generation (**⛔ HITL GATE 3: Images**)

1. Confirm whether the user wants to use **their own real desk photos/clips** or **generated photorealistic *Gundam Assemble* reference visuals** (or a mix).
2. **STRICT MINIATURE ACCURACY, POSE-LOCK & SCALE RULES (Reference-Grounded Generation):**
   - Before generating ANY image or Google Flow video clip of a *Gundam Assemble* unit or tabletop scene:
     1. Look up the target unit(s) and relevant board/terrain/token references in [Miniature Visual References](./references/miniature-visual-references.md) and **verified physical dimensions (`scale_specs`)** in `database/miniature_scale_reference.md` (or `database/master_database.json` → `miniature_reference.scale_specs`). Never assume every mini is 50mm!
     2. Inspect the local official Bandai photo(s) under `assets/miniature-references/` with `read_file` to verify the exact sculpt, fixed pose, flight peg, weapon hand, base footprint (`1-hex` / `2-hex` / `3-hex` / `Boss`), and real-world proportions vs. `48×42mm` hex bases, `20mm` D10 dice, cards (`63×88mm` / `100×148mm`), and adult fingertips (`~17mm`).
     3. Pass the exact absolute local reference image path(s) and each unit's `prompt_scale_cue` into the `image-generator` / Flow `Image` prompt using the **Reference-Grounded Prompt Protocol** in [miniature-visual-references.md](./references/miniature-visual-references.md).
   - **NEVER** modify the mobile suit's armor, swap weapon hands, invent custom weapons, change its silhouette, or stylize it into anime/fan-art mecha — it MUST match the real ~1/350–1/360 Bandai plastic tabletop miniature on its molded black hexagonal base!
   - **RIGID STATUE POSE-LOCK RULE (Google Flow):** Miniatures are **solid, non-articulated plastic statues** — they cannot bend joints, turn heads, or animate limbs. When using **Google Flow**, follow the **Keyframe-First Rigid-Statue Protocol** in [miniature-visual-references.md](./references/miniature-visual-references.md#1b-google-flow-rigid-statue-video-protocol-anti-pose-drift--scale-realism):
     - Upload Bandai photos only to **`Uploads` / `Images`** (NEVER `Characters`).
     - Generate & QA-approve a locked `9:16` **Start Frame** in `Mode: Image` (or `image-generator`) first.
     - Animate **camera movement and external desk props ONLY** via **`Mode: Video` -> `Video type: Frames`** (`Flow Agent: OFF`, `Omni 1.2 Flash`, `720p`, `9:16`) using only camera/prop motion verbs and the **Rigid Plastic Statue Lock** clause.
   - **SINGLE-BASE FOOTPRINT QA RULE:** Every 1-hex miniature's feet or vertical black flight peg MUST sit **cleanly centered inside ONE single molded `48×42mm` black hexagonal base** (and `2-hex`/`3-hex`/`Boss` units on their exact joined base) — NEVER straddling two map hex tiles, stepping onto adjacent terrain/bases, or floating without its own black hex base!
3. If generating visuals:
   - **For 9:16 Google Flow video clips (Primary):** Generate & visually verify locked `9:16` Start Keyframes first using the **12 archetypes & explicit camera coordinates** in [Keyframe Cinematography Playbook](./references/keyframe-cinematography-playbook.md) (rotate angles/distances across `S01`–`S06`, via `image-generator` or `0`-credit Flow `Nano Banana 3` `Mode: Image` — **always glossy black `20 mm` D10 dice from Frame #1**), then render via Flow `Video -> Frames` (`Omni 1.2 Flash 720p`, `Flow Agent: OFF`). Follow **`AGENTS.md` Section 3 (Dice-Physics, Anti-Ping-Pong & Credit-Discipline Law)**: ALWAYS use **one-way play-once + hold last frame (`tpad=stop_mode=clone`) — ZERO ping-pong zoom-in/zoom-out** — on every video clip; if dice DO move, start from an empty foreground area and animate a **toss-in & complete stop** (never drift/roll back out or reverse), prefer **`4s` (`12 cr`)** static orbits + `0`-credit Ken Burns (`S01`/`S04`/`S05` reuse) to keep episodes at **`24–48 cr/EP`**, and run a **5-Frame Object-Count & Pose-Drift QA** (`0% / 25% / 50% / 75% / 100%`) on any clip with moving props.
   - **For 4:3 static frames (Optional / Canva Fallback):** Launch `image-generator` subagent(s) (4:3 landscape framing; **NO embedded text or watermarks**) with the exact local reference path(s) and `prompt_scale_cue`s.
   - Ground prompts in verified real *Gundam Assemble* components: exact ~1/360 Gunpla miniature sculpts at authentic relative mm heights (`32mm`–`133mm`), official hex grid map (`GM01`/`GM02`, `~54mm` map hexes), rocky hex terrain (`TE01`), glossy **D10 dice** (`~20mm`, NEVER D20), and real Thai desk props.
   - Copy generated outputs into `assets/<ep-slug>-visuals/` with clean filenames (`<ep>-s01-...jpg` / `.mp4`, etc.).
4. Visually inspect every generated image or video clip (start, middle, end frames) side-by-side against the official reference image(s) with `read_file` to catch:
   - **Cast fidelity errors:** Any extra, missing, or unapproved miniature not explicitly listed in that scene's approved Gate 2 HTML Storyline `cast` list (e.g., an unrelated background unit sneaking into a Solo Hero scene)
   - **Pose drift / articulated limbs** (any arm, leg, head, wing, or weapon moving relative to the hex base in video)
   - **Scale errors** (e.g., minis sized like 125mm 1/144 Gunpla in a hand, `Char's Zaku II` taller than `Epyon`, `Torohachi` as big as `Unicorn`, or oversized D10 dice)
   - **Sculpt/weapon inaccuracies** or **base footprint errors** (feet/peg straddling outside its own black hexagonal base)
   - Wrong dice (e.g., D20 or D6 instead of D10), deformities, or unwanted text/watermarks
   Regenerate any scene that fails QA BEFORE presenting to the user.
5. **⛔ STOP — WAIT FOR USER APPROVAL (Gate 3):** Show/link every scene keyframe and video clip (with a 1-line description of what each depicts) and wait for the user to approve all visuals (or ask to regenerate/swap specific scenes) before building the invideo timeline.

---

## Phase 4 — $0 Local Hybrid Timeline, Animated Captions & Safe-Zone Overlays (**⛔ HITL GATE 4: Draft / Timeline Review**)

**Primary `$0` Local Hybrid Workflow (FFmpeg `libass` + Edge-Headless PNGs via `render_reel.py`):**
Follow every safe-zone, Thai optical sizing, and motion standard in [Overlay Safe Zones & Editorial Design](./references/overlay-safe-zones-and-design.md#3d-animated-spoken-captions--text-motion-recipes-industry-standard--local-0):

1. **Audio Prep & Phrase Pause Detection (`silencedetect`):**
   - Generate per-scene Thai TTS clips via **`scripts/prepare_episode_tts.py`** — **PaxaLabs TTS (`paxa-tts-flash-v2`, default `kluaytod`)** primary (reads `PAXA_API_KEY`, translates `<short pause>`/`<long pause>` to `[...]` tags), automatically falling back to **Gemini 3.8 Flash TTS** (`Fenrir`, batched `2–3 scenes/request` + `retry_options={"attempts": 1}`) and local **`edge-tts`** (`th-TH-NiwatNeural`, `$0`)! Lock official Bandai card ability order and consistent `Skill` / `สกิล`, `Ability` / `อะบิลิตี้`, or `ความสามารถ` wording at Gate 2 first, trim leading/trailing silence (`silenceremove=-45dB`), and run `ffmpeg -af silencedetect=noise=-32dB:d=0.10` on each trimmed `.wav` to map natural spoken pauses (`1.5–3.5s` beats) for Band 3 captions and `S04` card swaps.
2. **Asset Freshness & Cast Verification:**
   - Check `LastWriteTime` across **both** `assets/<ep>-visuals/keyframes/` and `assets/<ep>-visuals/clips/` so the newest Solo-Hero keyframes (`image` + Ken Burns `zoompan`) or Flow `.mp4` clips match each scene's Gate 2 approved `cast` 1:1 (never accidentally pull older multi-unit V1 clips into a Solo-Hero scene).
3. **Edge-Headless Band 1 & Card Spotlight PNG Overlays (`HarfBuzz/Chromium ONLY`):**
   - Render `1080×1920` transparent RGBA PNGs (`--default-background-color=00000000`, `@font-face` `Kanit-ExtraBold.ttf` & `Prompt-SemiBold.ttf`) — OR **FFmpeg `libass` (`HarfBuzz-ng`)** — for **Band 1** (`Y: 292–460 px`, `X: 85–875 px`) and **Band 2** official Bandai card spotlights (`S04`, `495 px` hero + tucked `360 px` side cards). **NEVER** use Pillow `draw.text()` for Thai text boxes/pills (Windows Pillow has `libraqm=False` and drops/merges stacked Thai vowels & tone marks such as `เบื่อ`, `กลิ่น`, `ตั้ง`, `น้ำ`, `ซ้ำ`). Leave Band 3 empty when using animated `libass` captions (or use a compact `790×224` Band 3 summary pill only if dense stat tables are preferred).
4. **Manifest + `ass_subs` Animated Captions + Local Draft Render:**
   - Write `canva/Gundam Assemble/<EP>/<ep>-manifest.json` (matching [ep02-v3-manifest-sample.json](./examples/ep02-v3-manifest-sample.json) or [ep02-v2-manifest-sample.json](./examples/ep02-v2-manifest-sample.json)) with:
     - `ass_defaults` + per-cue `ass_subs` (see [overlay-safe-zones-and-design.md](./references/overlay-safe-zones-and-design.md#3d-animated-spoken-captions--text-motion-recipes-industry-standard--local-0)): choose `display_mode` (`"soft_typewriter"` with `"chunk_fade_ms": 120` | `"karaoke_highlight"` | `"read_along"` | `"typewriter"` | `"rapid_pop"`), `style` (`"SubLine"` `62px` `Prompt SemiBold` | `"SubBox"` `58px` translucent pill | `"SubClimax"` `76px` `Kanit ExtraBold`), `anim` (`"frame0"` | `"pop"` | `"climax"` | `"slide_up"` | `"blur_snap"` | `"none"`), `#F5B841` (`&H0041B8F5&`) `highlight_color`, `pos` (`[480, 1215]`), and intact Thai word `chunks`.
     - For any `16:9` or `4:3` landscape video/image clip (e.g., anime skill callback or wide 2-player board shot), set `"fit_mode": "bezel_16x9"` (and optional `"bezel_png": "assets/overlays/mecha-tech-bezel-9x16.png"`) so `render_reel.py` frames it cleanly inside Band 2 (`1080×608` at `Y: 472–1080`) with zero black bars.
     - `bgm_file` (existing lo-fi `.wav` or auto-synthesized fallback), per-scene `sfx` (`Whoosh` / `Pop` / `Impact`), and `output_mp4` pointing to `<EP>-DRAFT.mp4`.
   - Render locally for **$0**:
     ```powershell
     python .agents/skills/gundam-assemble-reel-production/scripts/render_reel.py --manifest "canva/Gundam Assemble/<EP>/<ep>-manifest.json" --skip-tts
     ```
   - **Statistical Showdown `$0` Motion-HUD Renders:** Follow [statistical-showdown-playbook.md](./references/statistical-showdown-playbook.md) — render each scenario beat as a clean standalone sub-MP4 and stitch with FFmpeg `concat` (zero ghosting/bleed across beats), use `render_bar_strip_ffmpeg` for fast bar wipes, lock interactive data strictly inside `X: 60–885, Y: 288–1260` (bottom miniature cutouts only in `Y: 1320–1880`), verify D10-tile-to-HP arithmetic parity, and pair key tile pops / KO / `-4°` stamp slams with crisp `30–250 ms` Micro-SFX (`-11` to `-16 dB`).
5. **Pre-Gate 4 Multimodal QA (`audit_reel_mp4.py` + 3×3 Scene Sheet + Animation Proof Strip):**
   - Run `audit_reel_mp4.py` (`0` blockers required: `1080×1920`, `30 fps`, stereo, `max_volume < -0.3 dB`, `mean_volume` within `[-20, -10] dB`).
   - Extract **a 3×3 per-scene contact sheet**, **a 4-frame animation proof strip** (e.g., `0.00s, 0.70s, 1.50s, 2.50s` for Typewriter Reveal or `+0.01s, +0.05s, +0.10s, +0.22s` for Pop Overshoot), AND the **1:1 native-width `*_textbox_qa.png` sheet** (auto-generated by `audit_reel_mp4.py`), and inspect all sheets via `read_file` (`MediaResolution: "high"` on `*_textbox_qa.png`).
   - Verify `thai_shaper_check.status == "PASS"`, Frame `0.00s` instant visibility (`0 ms` fade-in), `X: 85–875` safe zones, `<= 2` lines per caption, **every stacked Thai vowel + tone mark (`เบื่อ`, `กลิ่น`, `ตั้ง`, `น้ำ`, `ซ้ำ`) completely visible and clearing pill borders**, and zero cast/scale regressions.
6. **⛔ STOP — WAIT FOR USER APPROVAL (Gate 4):** Present clickable links to `<EP>-DRAFT.mp4`, `<EP>-DRAFT.srt`, `<EP>-DRAFT.ass`, QA sheets, exact scene timestamps, and the **`social-reel-qa` scorecard** before promoting to Final.

**Optional Alternatives (`HyperFrames` or `invideo` MCP):**
- **HyperFrames (requires Node.js):** Build an HTML/CSS/JS `1080×1920` composition with `Kanit`/`Prompt` Thai fonts, CSS/GSAP springs, safe-zone overlays, and audio sync, then render locally to MP4 via HyperFrames.
- **`invideo` MCP (when credits are available):** Follow [Overlay Safe Zones & Editorial Design](./references/overlay-safe-zones-and-design.md#4-invideo-implementation-recipe-verified-10801920) (`new_project` → `new_timeline` `1080×1920` `30fps` → `open_project_panel` → upload `.mp4`/`.wav`/`.ttf` → `run_script` `plan`/`apply` with `bounds().lines <= 2` → `check_timeline` + `capture` + `social-reel-qa` `timeline` mode → **⛔ STOP at Gate 4**).

> **Optional Static Fallback (Canva MCP):** Use `canva_canva:create-design` (`Instagram Story`, `1080×1920`) keeping all text strictly inside `Y: 290–465` and `Y: 1090–1330` (`X: 80–880`), export transparent PNG overlays (`transparent_background: true`), and composite via [render_reel.py](./scripts/render_reel.py).

---

## Phase 5 — Final Export & Verification

Only run after **Gate 4** is approved:

1. **Primary ($0 Local Promotion / Final Render):**
   - If the Gate 4 `<EP>-DRAFT.mp4` (and `.srt`/`.ass`) passed with no requested edits, promote directly to `canva/Gundam Assemble/<EP>/<EP>-POLISHED-FINAL.mp4` (`.srt` / `.ass`) and update `output_mp4`/`output_srt` in `<ep>-manifest.json`.
   - If adjustments were made after Gate 4, update `<ep>-manifest.json` (`output_mp4` = `<EP>-POLISHED-FINAL.mp4`) and re-run:
     ```powershell
     python .agents/skills/gundam-assemble-reel-production/scripts/render_reel.py --manifest "canva/Gundam Assemble/<EP>/<ep>-manifest.json" --skip-tts
     ```
2. *(Alternative — if using `invideo` MCP)*: Call `invideo_invideo:export` (`quality: "1080"`, `fps: 30`, `encode_quality: "best"`, `target_lufs: -14`), monitor status via `read`, and download the finished `1080×1920` MP4 into `canva/Gundam Assemble/<EP>/`.

---

## Phase 6 — Final Delivery (`social-reel-qa` `final` Mode Required)

1. **Run Automated & Visual Final QA (`social-reel-qa` `final` mode):**
   - Run the MP4 auditor (with `--manifest` for stacked-Thai detection & 1:1 text-box QA) against the exported file:
     ```powershell
     python .agents/skills/social-reel-qa/scripts/audit_reel_mp4.py --input "<final.mp4>" --manifest "<ep>-manifest.json" --sheet "<scratch_qa_sheet.jpg>" --textbox-sheet "<scratch_textbox_qa.png>"
     ```
   - Inspect `<scratch_qa_sheet.jpg>` AND `<scratch_textbox_qa.png>` (`MediaResolution: "high"`) with `read_file` and output the `social-reel-qa` (`final` mode) scorecard (`0` `BLOCKER`s allowed: `1080×1920`, `30 fps`, stereo audio without clipping, `thai_shaper_check == PASS`, stacked Thai marks intact inside every text box, Frame 0 hook visible, and zero rendering/safe-zone regressions).
2. **Deliver Clickable Links:**
   - Live editable invideo timeline URL
   - Final polished local `.mp4` (and `.srt` if generated) + exact scene timestamps
   - HTML Storyline Review file (`<ep>-storyline-review.html`) for episode records.
