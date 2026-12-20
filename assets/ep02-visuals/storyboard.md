# Google Flow Production Plan (v2 Keyframe-First) — EP 02 (`ST01-U04` Char's Zaku II)

- **Flow Project Title:** `Gundam Assemble EP02 - Chars Zaku II`
- **Flow Project URL:** https://flow.google.com/project/11d27b23-df85-412c-afcd-4437961fe899
- **Workflow:** **Keyframe-First (`image-generator` 9:16 Locked Start Keyframes → Side-by-Side Pose/Scale QA → Google Flow `Video -> Frames`, `Flow Agent: OFF`, `Omni 1.2 Flash`, `720p`, `9:16`, `x1`)**
- **Target Format:** `9:16` Vertical (TikTok / Reels / YouTube Shorts)
- **Autonomy Mode:** `auto` *(Black-dice re-rolls complete: `ep02-s02..s05.mp4` regenerated in-app via 0-credit `Nano Banana 3` dice recolor + `Omni 1.2 Flash 720p 8s` `Video -> Frames` + 0-credit `1080p Upscaled` downloads — all 4 passed 3-Frame Pose-Drift & Black-Dice QA! Total black-dice re-roll spend: `120 credits` across 4 final clips + 1 discarded `s05` retry; `332` PRO credits remaining after EP03 `s02`.)*
- **Audio Policy:** Ambient tabletop sound effects only (`No dialogue, no speech, no background music, no on-screen text`). Thai TTS (`th-TH-NiwatNeural`) and Canva/FFmpeg text overlays are layered in post-production.
- **Mandatory Rules (`AGENTS.md` + `database/miniature_scale_reference.md`):**
  1. **Uploads/Images ONLY (NEVER `Characters`):** Never upload miniatures or keyframes into Flow's `Characters` tab.
  2. **Keyframe-First `Video -> Frames`:** Always place the QA-approved `9:16` Start Keyframe into Flow's `Start` slot (`Video -> Frames`), never `Video -> Ingredients` alone.
  3. **Zero-Character-Action Verb Policy + Rigid Plastic Statue Lock:** No banned action verbs (`leaps`, `charges`, `swings`, `aims`, `fires`, `kicks`, `walks`, `turns`, `flies`, `reaches`, `poses`). Only camera motion, lighting reflections, or external desk props (human hand sliding the intact hex base like a chess piece, rolling D10 dice, card fanning) may move.
  4. **Single-Base Containment & True Scale:** Every miniature sits cleanly centered inside ONE `48×42 mm` black hex base at its exact verified mm scale (`S`–`XL`), never inflated to `125 mm` 1/144 HG Gunpla size.
  5. **3-Frame Pose-Drift QA Gate:** Visually inspect `0% / 50% / 100%` frames of every rendered Flow video clip before keeping or downloading.

---

## Verified Unit Scale & Sculpt Reference Table (`database/miniature_scale_reference.md`)

| Unit ID | Unit Name | Scale Tier | Est. Total H × W (mm) | Base Footprint | Local Bandai Reference | Relative Scale & Pose Anchor |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `ST01-U04` | **Char's Zaku II** | **`M`** | **`65 × 49 mm`** | `48×42 mm` (`1-hex`) | `assets/miniature-references/ST01/ST01-U04-chars-zaku-ii.jpg` | Compact `~49 mm` body on center vertical black flight peg (bazooka top `~65 mm`). Shortest of the `ST01` trio; noticeably shorter than `Vidar` (`93 mm`). |
| `ST01-U02` | **Wing Gundam Zero (EW)** | **`L`** | **`67 × 77 mm`** | `48×42 mm` (`1-hex`) | `assets/miniature-references/ST01/ST01-U02-wing-gundam-zero-ew.jpg` | Same height as `Char's Zaku II` (`67 mm` vs `65 mm`), but **`~77 mm` wide** (four white feathered wings + Twin Buster Rifle extend wider than its `48×42 mm` base). |
| `ST01-U01` | **RX-78-2 Gundam** | **`M`** | **`69 × 67 mm`** | `48×42 mm` (`1-hex`) | `assets/miniature-references/ST01/ST01-U01-gundam-rx78-2.jpg` | Slightly taller than `Char's Zaku II` (`69 mm`) on short black riser peg; horizontal pink Beam Saber extends wide (`67 mm`). |
| `ST01-U06` | **Gundam Vidar** | **`XL`** | **`93 × 62 mm`** | `48×42 mm` (`1-hex`) | `assets/miniature-references/ST01/ST01-U06-gundam-vidar.jpg` | **Tallest (`~1.43×` taller than Char's Zaku II)** due to high vertical flight peg + raised right-hand dark Handgun. |

**Tabletop Anchors:** `1-hex base = 48×42 mm` | `GM01/GM02 map hex = ~54–55 mm` (`3–4 mm` border) | `D10 die = ~20 mm` (`~1/3` MS height) | `Tactics Card = 63×88 mm` (`~1.35×` taller than Zaku) | `Unit Card = 100×148 mm` (`~2.3×` taller than Zaku) | `TE01 terrain tier = ~35–40 mm` | `Adult index fingertip = ~17 mm` (`~1/3` of hex base).

---

## Shot List (`S01`–`S06` · `Video -> Frames` · `Omni 1.2 Flash · 720p · 9:16 · x1`)

### `S01` — SEO Verdict Hook (`0:00–0:04` · Duration: `3.92s` · `12 credits` · Status: **`PASSED_QA`** · Local: `assets/ep02-visuals/clips/ep02-s01.mp4`)
- **Start Keyframe:** `assets/ep02-visuals/keyframes/ep02-s01-start.jpg` (Flow Asset: `ep02-s01-start.jpg`)
- **Video Type:** `Frames` (`Start` slot = `ep02_s01_start.jpg`, `End` slot = empty)
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 photorealistic macro tabletop video on a hobby desk. A smooth, slow low-angle camera dolly push-in glides past the static foreground-left Char's Zaku II miniature toward the soft-focus Wing Gundam Zero EW miniature behind low rocky terrain cover, with shallow depth of field and warm desk-lamp rim light glinting gently across the painted plastic armor edges.

RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniatures are solid, glued, one-piece non-articulated plastic tabletop figurines permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera and lighting reflections move. Quiet tabletop room tone only. No dialogue, no speech, no music, no text, no watermarks.
```

---

### `S02` — Identity & The Flex: Char Kick Combo (`0:04–0:15` · Duration: `7.93s` · Status: **`RESTORED_ORIGINAL_DICE`** · Local: `assets/ep02-visuals/clips/ep02-s02.mp4`)
- **Active Clip Note:** Restored original clip from `_prev_colored_dice/` (cleaner rolling-dice physics; black-dice rolling re-roll briefly spawned a 3rd die at `4s` and is archived at `assets/ep02-visuals/clips/_prev_black_dice/ep02-s02.mp4`). Static black-dice clips `S03`/`S04`/`S05` remain active.
- **Start Keyframe:** `assets/ep02-visuals/keyframes/ep02-s02-start.jpg` (0-credit Flow `Nano Banana 3` black-dice edit: `Recoloring dice in reference photo`)
- **Video Type:** `Frames` (`Start` slot = `ep02_s02_start.jpg`, `End` slot = empty)
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 realistic overhead-angled tabletop gameplay video on a flat brown hex grid battle mat. An adult hobbyist's thumb and index finger (~17mm fingertip width) pinch the outer rim of the solid black hexagonal base (~48x42mm) of the rigid Char's Zaku II miniature and smoothly slide the entire intact black hexagonal base forward across three hex tiles like a board-game chess piece until it stops adjacent to the static RX-78-2 Gundam miniature on its own black hexagonal base. Immediately afterward, two glossy black 20mm 10-sided D10 dice roll into the lower foreground and settle on the hex mat. Smooth subtle camera follow with natural hobby-desk lighting.

RIGID PLASTIC STATUE LOCK: Both Gundam Assemble miniatures are solid, glued, one-piece non-articulated plastic tabletop figurines permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO flight-peg flexing. Only the human hand sliding the intact hex base, the rolling D10 dice, and subtle camera motion occur. Soft plastic sliding sound and crisp D10 dice clatter on a game mat. No dialogue, no speech, no music, no text, no watermarks.
```

---

### `S03` — Pros vs Cons Macro (`0:15–0:23` · Duration: `8.00s` · `1080×1920` · `24 credits` · Status: **`PASSED_QA_BLACK_DICE`** · [Clip](https://flow.google.com/project/11d27b23-df85-412c-afcd-4437961fe899/edit/6299512d-244d-4ff3-a503-f1749d73c0ea) · Local: `assets/ep02-visuals/clips/ep02-s03.mp4`)
- **Start Keyframe:** `assets/ep02-visuals/keyframes/ep02-s03-start.jpg` (0-credit Flow `Nano Banana 3` black-dice edit: `Recolor die in reference photo`)
- **Video Type:** `Frames` (`Start` slot = `ep02_s03_start.jpg`, `End` slot = empty)
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 photorealistic macro tabletop showcase on a dark matte hex grid playmat. A smooth, slow 15-degree macro camera orbit arcs gently around the static Char's Zaku II miniature and the resting yellow lightning Energy tokens, orange-red octagonal Damage tokens, and 20mm glossy black D10 die beside its black hex base, catching warm key-light reflections on the painted plastic armor, glossy acrylic tokens, and dark die facets while blurred hobby tools and a 44mm paint jar sit in the background.

RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO anime transformation. Only the camera and lighting reflections move. Quiet studio desk ambience only. No dialogue, no speech, no music, no on-screen text, no watermarks.
```

---

### `S04` — Tactics Cards Synergy (`0:23–0:32` · Duration: `8.00s` · `1080×1920` · `24 credits` · Status: **`PASSED_QA_BLACK_DICE`** · [Clip](https://flow.google.com/project/11d27b23-df85-412c-afcd-4437961fe899/edit/4efb1e6d-7923-4b4f-b369-102ca107c681) · Local: `assets/ep02-visuals/clips/ep02-s04.mp4`)
- **Start Keyframe:** `assets/ep02-visuals/keyframes/ep02-s04-start.jpg` (0-credit Flow `Nano Banana 3` black-dice edit: `Recolor translucent die on right`)
- **Video Type:** `Frames` (`Start` slot = `ep02_s04_start.jpg`, `End` slot = empty)
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 photorealistic top-down angled tabletop close-up on a dark blue-charcoal space hex grid mat. While the static Char's Zaku II miniature remains completely undisturbed in its upper-left black hexagonal base, a smooth slow camera push-in glides toward the three fanned face-down crimson-and-gold matte-sleeved 63x88mm tactical game cards, translucent acrylic Energy and Damage tokens, and glossy 20mm black D10 die, with warm desk-lamp light shifting gently across the card sleeves and painted plastic edges.

RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO anime transformation. Only the camera and lighting reflections move. Quiet studio tabletop ambience only. No dialogue, no speech, no music, no text, no watermarks.
```

---

### `S05` — 3-Unit ST01 Team Comp (`0:32–0:40` · Duration: `8.00s` · `1080×1920` · `24 credits` · Status: **`PASSED_QA_BLACK_DICE`** · [Clip](https://flow.google.com/project/11d27b23-df85-412c-afcd-4437961fe899/edit/4fada160-8211-494f-b074-b200a3ceef06) · Local: `assets/ep02-visuals/clips/ep02-s05.mp4`)
- **QA Note:** Straight-in center push-in + rack focus; 3-Frame QA confirmed **exactly 3 rigid miniatures, 0% pose drift, true height hierarchy (`65mm < 69mm < 93mm`), and 2 glossy black D10 dice**. Reused for `assets/ep03-visuals/clips/ep03-s05.mp4` (`0 credits`).
- **Start Keyframe:** `assets/ep02-visuals/keyframes/ep02-s05-start.jpg` (0-credit Flow `Nano Banana 3` black-dice edit: `Recoloring dice in miniature photo`)
- **Video Type:** `Frames` (`Start` slot = `ep02-s05-start.jpg`, `End` slot = empty)
- **Flow `Video -> Frames` Prompt (v2 — Straight-In Push-In, No Pan):**
```text
Vertical 9:16 photorealistic tabletop squad showcase on a dark matte hex grid mat with low rocky terrain softly blurred behind. A very slow, steady straight-in center camera push-in (NO horizontal panning, NO sideways movement) glides gently closer toward the exact static three-unit triangle in the Start frame while shallow rack focus shifts smoothly from the two foreground 20mm glossy black D10 dice onto the three static miniatures—preserving their exact relative heights (compact 65mm Char's Zaku II front-left, 69mm RX-78-2 Gundam center-back, and tallest 93mm Gundam Vidar front-right) and keeping EXACTLY THREE miniatures ONLY on the board with ZERO extra or fourth miniature appearing anywhere.

RIGID PLASTIC STATUE LOCK: All three Gundam Assemble miniatures are solid, glued, one-piece non-articulated plastic tabletop figurines permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing or saber motion. Only the straight-in camera push, focal plane, and subtle desk-lamp reflections move. Subtle quiet room ambience only. No dialogue, no speech, no music, no text, no watermarks.
```

---

### `S06` — S-TIER Verdict Hero Shot (`0:40–0:46` · Duration: `5.97s` · `18 credits` · Status: **`PASSED_QA`** · Local: `assets/ep02-visuals/clips/ep02-s06.mp4`)
- **Start Keyframe:** `assets/ep02-visuals/keyframes/ep02-s06-start.jpg` (Flow Asset: `ep02-s06-start.jpg`)
- **Video Type:** `Frames` (`Start` slot = `ep02_s06_start.jpg`, `End` slot = empty)
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 cinematic hero tabletop portrait on a flat dark matte hex grid mat with dramatic crimson and warm amber-gold rim lighting. A slow, smooth camera crane-up and gentle push-in glides toward the static Char's Zaku II miniature dead-center in razor-sharp macro focus while warm golden rim light sweeps gently across its painted armor edges and the softly blurred taller Gundam Vidar and RX-78-2 Gundam miniatures remain stationary in the background bokeh.

RIGID PLASTIC STATUE LOCK: All Gundam Assemble miniatures are solid, glued, one-piece non-articulated plastic tabletop figurines permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO anime transformation. Only the camera and lighting reflections move. Quiet moody studio ambience only. No dialogue, no speech, no music, no text, no watermarks.
```
