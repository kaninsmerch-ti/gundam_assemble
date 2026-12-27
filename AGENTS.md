# Gundam Assemble Workspace Rules (Google Flow Pose-Lock & Scale Realism)

These rules apply unconditionally to **all** image generation, Google Flow (`https://flow.google.com`) video generation, and Reel production inside the `Gundam Assemble` workspace.

---

## 1. Rigid Non-Articulated Miniature Pose-Lock Law

*Gundam Assemble* miniatures are **solid, glued, one-piece unpainted/painted plastic tabletop figurines** (`~1/360` scale), **NOT** articulated action figures or anime mecha. They have **zero movable joints** and **cannot change pose**.

### Mandatory Google Flow Keyframe-First Workflow

1. **NEVER put miniatures in Flow's `Characters` tab:** Always upload Bandai miniature reference images to **`Uploads`** / **`Images`** as rigid physical props/sculpts. Treating a miniature as a `Character` triggers Flow's character-rigging and body-animation priors, which bends joints and alters poses.
2. **NEVER rely on `Video -> Ingredients` alone for hero miniature shots:** Direct Ingredients-to-Video re-poses and animates limbs.
3. **Generate & Verify a Locked Start Keyframe FIRST:**
   - Compose the exact `9:16` (or `4:3`) tabletop shot in **`Mode: Image`** (`Nano Banana 2.1` / `Nano Banana Pro`) or local `image-generator` grounded in the official Bandai photo(s) under `assets/miniature-references/...`.
   - Visually inspect the generated keyframe side-by-side against the official Bandai reference using `read_file` to verify:
     - Exact sculpt silhouette, limb angles, weapon orientation, and flight peg/stance match 1:1.
     - **Single-Base Footprint:** Every miniature's feet or peg sits cleanly centered inside **one** molded black hexagonal base (`48×42 mm` for 1-hex units; `2-hex` / `3-hex` / `Boss` only for multi-hex units).
     - Exact real-world scale against adjacent minis, dice, cards, terrain, and hands.
4. **Animate Camera & External Props ONLY via `Video -> Frames`:**
   - Set **`Flow Agent` toggle OFF** (Manual Mode).
   - Set **`Mode: Video` -> `Video type: Frames`**, place the verified keyframe in the **`Start`** slot (and optionally a pre-verified end composition in **`End`** for a clean camera push or rigid chess-piece slide).
   - Recommended model: **`Omni 1.2 Flash`** (`720p`, `9:16`).

### Zero-Character-Action Verb Policy

In **all** `Image` and `Video` prompts involving miniatures, describe **only** camera motion, lighting shifts, and external physical interactions.

| BANNED Verbs (Cause Pose Drift / Limb Animation) | ALLOWED Motion Verbs (Rigid Statue Safe) |
| :--- | :--- |
| `leaps`, `jumps`, `charges`, `rushes`, `dashes` | `camera slowly dollies in`, `smooth macro orbit 15 degrees`, `slow push-in` |
| `swings`, `slashes`, `strikes`, `kicks`, `punches` | `shallow rack focus from D10 die to miniature`, `subtle crane down` |
| `aims`, `fires`, `shoots`, `points`, `raises weapon` | `adult fingers pinch the black hex base and slide the entire rigid piece across two hex tiles like a chess piece` |
| `walks`, `runs`, `turns head`, `turns body`, `flies` | `glossy D10 dice tumble onto the hex mat beside the static figurine` |
| `reaches`, `flaps wings`, `comes alive`, `poses` | `warm desk lamp light glints across the painted plastic edges` |

### Mandatory Rigid-Statue Lock Clause (Copy Into Every Flow Prompt)

Include this exact lock block in every Flow `Image` and `Video -> Frames` prompt:

```text
RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.
```

### 3-Frame Pose-Drift QA Gate (Mandatory Before Keeping Any Flow Clip)

Before approving or downloading any generated Flow video clip for Gate 3:
- Visually inspect the **start (`~0s`), middle (`~50%`), and end (`~100%`) frames** side-by-side against the official Bandai reference image.
- If **any** arm, leg, head, wing, weapon barrel, or flight-peg angle shifts relative to the hex base, **reject and re-roll** with stricter camera-only phrasing (or lock both `Start` and `End` frames).

---

## 2. Realistic Scale & Tabletop Proportion Law

Never assume "all *Gundam Assemble* miniatures are 50 mm". Before writing **any** visual prompt, shot list, or Flow keyframe:

1. **Look up every unit's verified dimensions** in [`database/miniature_scale_reference.md`](database/miniature_scale_reference.md) or `miniature_reference.scale_specs` in [`database/master_database.json`](database/master_database.json).
2. **Enforce real-world relative proportions** in every multi-object prompt using exact mm anchors:
   - **1-Hex Black Plastic Base:** `48 mm` point-to-point × `42 mm` flat-to-flat × `4 mm` thick (fits inside a `~54–55 mm` map hex cell with a `~3–4 mm` border).
   - **Standard Standing 18 m MS (`PA01-U01` RX-78-2):** `~56 mm` total height (`~1.19×` hex base width; `~12 mm` taller than a `44 mm` Mr. Hobby paint jar).
   - **Extreme Height Spread Within Sets:** e.g., in `ST01`, `Char's Zaku II` (`65 mm`) < `Wing Zero EW` (`67 mm` tall, `77 mm` wide) < `RX-78-2` (`69 mm`) < `Barbatos` (`79 mm` tail tip) < `Vidar` (`93 mm` tall flight peg) < `Epyon EW` (`111 mm` tall vertical Beam Sword — `~1.7×` taller than Char's Zaku II!).
   - **Low-Profile / Petite / Twin-Pod Units:** `PA01 Guncannon` prone (`32 mm`), `Torohachi` (`38 mm`), `Ball` / `Oggo` / `Magella Top` (2 micro-units on **one** `48×42 mm` hex base).
   - **Multi-Hex Units (`~1/2400–1/3000` ships & giant MS):** `Sazabi` (`2-hex`, `~88 mm` base), `Musai` (`2-hex`), `White Base` / `Archangel` (`3-hex`, `~105–125 mm` long), `Dark Gundam Boss` (`multi-hex`, `~133 mm` tall).
   - **Tabletop Scale Anchors:** Glossy **D10 die** (`~20 mm` tall = `~1/3` MS height), **Tactics Card** (`63 × 88 mm` = `~1.6×` MS height), **Unit Card** (`100 × 148 mm` = `~2.6–3.0×` MS height), **`TE01` Terrain tier** (`~35–40 mm` tall), **adult index fingertip** (`~16–18 mm` wide = `~1/3` of a hex base; never make minis look like `125–130 mm` 1/144 HG Gunpla).

---

## 3. Dice-Physics, Anti-Ping-Pong & Credit-Discipline Law

Rules added after `EP02`/`EP03` black-dice re-roll lessons to prevent duplicate/backwards dice physics, avoid retroactive re-rolls, and cut Flow + TTS usage dramatically.

1. **Black D10 Dice From Frame #1:** Always generate glossy jet-black `20 mm` D10 dice (with crisp white engraved numbers) on the **first** keyframe — never colored/translucent dice that trigger costly retroactive re-rolls across episodes.
2. **Strict No-Ping-Pong / One-Way Play-Once + Hold Law (Camera & Dice):**
   - **NEVER use `ping-pong` (zoom-in/zoom-out or forward-reverse looping) on ANY clip.** Every video clip (camera push-in, macro orbit, rack focus, dice toss-in) MUST play **forward ONE TIME only** and then **stop & hold cleanly on its final frame (`tpad=stop_mode=clone`)** — never reversing back out or oscillating in-and-out.
   - **When dice DO move:** Start from an empty foreground area (matching Rule 3 — no resting dice already sitting there) and animate a natural **toss-in & full stop**: dice are tossed onto the hex mat from off-frame like a human roll, bounce naturally, and **come to a complete stop on the mat — NEVER continuing to drift, roll back out of frame, or reverse via `ping-pong`** (hold the settled final frame, or film a 5-second real tabletop clip on a phone for `0` credits).
3. **Start-Frame Consistency Rule:** **NEVER** prompt an object to `"enter"` or `"roll into"` frame if it is already sitting in the `Start` keyframe (causes mid-clip duplication, extra dice, or teleportation). Every moving prop verb must match the exact initial state of the `Start` image.
4. **5-Frame Object-Count QA Gate:** Before keeping any Flow clip that includes moving props (hands, dice, tokens), extract and inspect **`0% / 25% / 50% / 75% / 100%`** frames side-by-side — verify exact miniature count AND exact dice count on every single frame (not just `0% / 50% / 100%`).
5. **Google Flow Credit-Discipline Budget (`24–48 cr/EP` target):**
   - Use **`0`-credit `Nano Banana 3` 2K keyframes** + local FFmpeg Ken Burns (`zoom_in_slow`) for `S01` hooks, `S04` blurred card backdrops, and static showcase shots.
   - Reuse verified multi-unit squad clips (`S05`, `0 credits`).
   - Default to **`4s` (`12 cr`)** instead of `8s` (`24 cr`) for static camera-orbit/push-in shots (50% credit savings, **one-way play-once + hold last frame — NO ping-pong**).
   - Lock **both `Start` + `End`** (`0 cr` `Nano Banana 3`) on hero turntable shots (`S06`) for 1-take QA pass.
   - Always download **`1080p Upscaled` (`0 cr`)** — never `4K Upscaled` (`50 cr`).
6. **Pre-Production Gate Discipline (Zero Retroactive Re-Rolls):** Lock the **exact official Bandai card ability order** from `database/master_database.json` and lock your chosen terminology consistently across voiceover, overlays, and captions (**`Skill` / `สกิล`**, **`Ability` / `อะบิลิตี้`**, or **`ความสามารถ`** are all acceptable as long as they fit natural spoken flow and stay consistent within the episode) at **Gate 2** *before* generating any TTS audio, PNG overlays, or Google Flow clips.
7. **TTS Primary Engine & Quota Efficiency (`PaxaLabs` -> `Gemini` -> `edge-tts`):** Use **PaxaLabs TTS (`paxa-tts-flash-v2`, locked default voice `kluaytod`)** via `scripts/prepare_episode_tts.py` (reads `PAXA_API_KEY` from env or `.env`). When falling back to `gemini-3.8-flash-tts` (`Fenrir`) on Free Tier (`10 req/day`), batch **2–3 scenes per request** separated by `<long pause>` + FFmpeg split, set `retry_options={"attempts": 1}`, and fall back to `gemini-3.8-flash-lite-tts` (`21s` pacing) or local `edge-tts` (`th-TH-NiwatNeural`, `$0`) as needed. Lock exact official Bandai card ability order and consistent terminology (`Skill` / `สกิล`, `Ability` / `อะบิลิตี้`, or `ความสามารถ`) at **Gate 2** before synthesizing.

---

## 4. HarfBuzz/Chromium-Only Thai Text Boxes & 1:1 Stacked-Mark QA Gate (HARD FAIL)

Shared QA standard synced from `Affiliate Deals` to prevent missing/merged stacked Thai vowels & tone marks inside Band 1 pills, text boxes, captions, and covers:

1. **Zero Pillow `draw.text()` for Thai Overlays:** On Windows, Pillow ships with `libraqm=False`, causing stacked Thai upper vowels + tone marks (`ื+่`, `ิ+่`, `ั+้`, `้+ำ`, e.g., `เบื่อ`, `กลิ่น`, `ตั้ง`, `น้ำ`, `ซ้ำ`) to collide or vanish inside rounded pill boxes. **ALL** Thai text boxes, Band 1 pills, Band 3 captions, and covers **MUST** be rendered via **FFmpeg `libass` (`HarfBuzz-ng`)** or **Edge-headless Chromium (`@font-face`)**.
2. **Automated AST Shaper Check (`audit_reel_mp4.py`):** `.agents/skills/social-reel-qa/scripts/audit_reel_mp4.py` scans active rendering scripts (`render_reel.py` + any `--check-script`) via AST and fails with a `BLOCKER` if Pillow `draw.text()` is used while `libraqm=False`.
3. **Mandatory 1:1 Zoomed Text-Box Inspection (Before Gate 4 & Final Delivery):** Run `audit_reel_mp4.py --manifest "<ep>-manifest.json"` and inspect the generated **`*_textbox_qa.png` (native `1080px`-wide Band 1 & Band 3 crops, `MediaResolution: "high"`)** via `read_file`. Check every stacked Thai syllable reported in `stacked_thai_clusters` character-by-character — **FAIL immediately** if any vowel/tone mark is missing, merged, floating, or clipped by a pill border.
