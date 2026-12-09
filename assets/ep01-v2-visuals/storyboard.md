# EP 01 · V2 — Google Flow Storyboard (Keyframe-First Rigid-Statue Protocol)

- **Active Flow Project:** `Gundam Assemble EP01 V2` (`https://flow.google.com/project/d2673cc4-620b-4da2-a25d-83f8ca32a73c`)
- **Active Browser Subagent (`keep alive`):** `93918b7d-6d4b-4f80-8acf-6e8855d6c2ce`
- **Phase 3A Keyframe Settings (`Mode: Image`):** `Flow Agent: OFF`, Aspect Ratio `9:16`, Model `Nano Banana 2.1`, Output `x1` — **Verified `0 credits`** (`6/6` passed QA)
- **Phase 3B Video Settings (`Mode: Video -> Frames`):** `Flow Agent: OFF`, `Video type: Frames` (`Start` = locked `9:16` keyframe), Aspect Ratio `9:16`, Model **`Omni 1.2 Flash`**, Resolution **`720p`**, Duration `8s`, Output `x1` (`24 credits/clip`; downloaded at **`1080p Upscaled`** `0 credits`)
- **Local Reference Folder:** [`assets/ep01-v2-visuals/flow-ingredients/`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/flow-ingredients/)
- **Local Keyframes Folder:** [`assets/ep01-v2-visuals/keyframes/`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/keyframes/)
- **Local Clips Folder (`1080×1920`):** [`assets/ep01-v2-visuals/clips/`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/clips/)

---

## Gate 3 Visual & Pose-Drift QA Summary (`6/6 PASS`)

| Scene | Start Keyframe (`9:16`) | Video Clip (`1080p Upscaled`) | Status | 3-Frame Pose-Drift (`0% / 50% / 100%`) & Scale QA |
| :---: | :--- | :--- | :---: | :--- |
| **`S01`** | [`ep01-v2-s01-start.jpg`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/keyframes/ep01-v2-s01-start.jpg) | [`ep01-v2-s01.mp4`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/clips/ep01-v2-s01.mp4) | **PASS** | Actual `1/100 MG RX-78-2` Gunpla on dusty glass/wood shelf (`0` minis/boxes); smooth dolly pan, zero drift. |
| **`S02`** | [`ep01-v2-s02-start.jpg`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/keyframes/ep01-v2-s02-start.jpg) | [`ep01-v2-s02.mp4`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/clips/ep01-v2-s02.mp4) | **PASS** | Solo `ST01-U01` (`69 mm`) + official `ST01` box + `GM01` + `TO01` + `D10` dice; fingers pull back cleanly, zero pose drift. |
| **`S03`** | [`ep01-v2-s03-start.jpg`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/keyframes/ep01-v2-s03-start.jpg) | [`ep01-v2-s03.mp4`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/clips/ep01-v2-s03.mp4) | **PASS** | Unpainted grey `ST01-U01` + `26 mm` Thai 10-Baht coin + cardboard hex + sprue/nippers; gentle pan, zero pose drift. |
| **`S04`** | [`ep01-v2-s04-start.jpg`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/keyframes/ep01-v2-s04-start.jpg) | [`ep01-v2-s04.mp4`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/clips/ep01-v2-s04.mp4) | **PASS (Re-roll #1)** | Initial take failed (`RX-78-2` morphed); re-roll with stricter lock keeps both `Char's Zaku II` (`65 mm`) & `RX-78-2` (`69 mm`) 100% rigid + `D10` dice. |
| **`S05`** | [`ep01-v2-s05-start.jpg`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/keyframes/ep01-v2-s05-start.jpg) | [`ep01-v2-s05.mp4`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/clips/ep01-v2-s05.mp4) | **PASS** | All 6 `ST01` minis at true Bandai height spread (`65–111 mm`) on individual `48×42 mm` hex bases + `D10` dice; slow pull-back, zero pose drift. |
| **`S06`** | [`ep01-v2-s06-start.jpg`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/keyframes/ep01-v2-s06-start.jpg) | [`ep01-v2-s06.mp4`](file:///c:/Time/Project/Gundam%20Assemble/assets/ep01-v2-visuals/clips/ep01-v2-s06.mp4) | **PASS** | Solo `ST01-U01` (`69 mm`) hero portrait on dark hex mat + `20 mm` `D10` dice; smooth push-in, zero pose drift. |

---

## Mandatory Rigid-Statue Lock Clause (`AGENTS.md`)

Include this exact lock block in every Flow `Image` and `Video -> Frames` prompt involving miniatures (`S02`–`S06`):

```text
RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.
```

---

## Shot List (`S01`–`S06`)

- **Status:** `downloaded_and_qa_passed` (`assets/ep01-v2-visuals/clips/ep01-v2-s01.mp4`)
- **Phase 3A (`Mode: Image`, `9:16`, `Nano Banana 2.1`):**
  - **Attached Refs:** *None* (`0` miniature references)
  - **Keyframe Prompt:**
    > Photorealistic 9:16 vertical hobby-room photograph (NO text, NO watermarks, NO logos). Center middle third (Band 2): an actual assembled 1/100 Master Grade (MG) RX-78-2 Gundam Gunpla model kit (~180mm tall, crisp panel-lined white/blue/red/yellow armor, holding Beam Rifle and Shield, standing upright in a classic static museum pose) sitting quietly inside a glass-and-wood display cabinet alongside softly blurred 1/144 HG and 1/100 MG Gunpla kits behind it. Subtle fine dust particles on the wooden shelf catching warm late-afternoon window light. Clean softly blurred dark cabinet headroom in upper third (Band 1) and clean wooden shelf foreground in lower third (Band 3). ZERO Gundam Assemble miniatures, ZERO black hex bases, ZERO product boxes, ZERO dice.
- **Phase 3B (`Mode: Video -> Frames`, `Omni 1.2 Flash 720p`, `9:16`, `Flow Agent: OFF`):**
  - **Start Frame:** `assets/ep01-v2-visuals/keyframes/ep01-v2-s01-start.jpg`
  - **Video Prompt:**
    > Slow smooth macro camera dolly pan across the glass-and-wood display cabinet past the static assembled 1/100 MG RX-78-2 Gundam Gunpla standing untouched on the shelf. Warm late-afternoon window light catches fine dust specks on the shelf surface, shallow depth of field. The Gunpla model kit remains completely motionless like a static plastic display piece. Realistic hobby-room photography, 9:16 vertical.

---

### `S02` — Honest Reveal (`ST01` Official Box + Solo `ST01-U01` RX-78-2 on `GM01`)
- **Status:** `downloaded_and_qa_passed` (`assets/ep01-v2-visuals/clips/ep01-v2-s02.mp4`)
- **Phase 3A (`Mode: Image`, `9:16`, `Nano Banana 2.1`):**
  - **Attached Refs (`Uploads`):** `01-st01_u01_rx78.jpg`, `07-st01_box_cover.jpg`, `09-gm01_tabletop.jpg`, `11-to01_tokens.jpg`
  - **Keyframe Prompt:**
    > Photorealistic 9:16 vertical hobby-desk macro photograph (NO overlay text, NO watermarks). Center middle third (Band 2): an adult hobbyist's thumb and index fingertips (~17mm wide = ~1/3 of a hex base) gently set ONE painted ST01-U01 RX-78-2 Gundam miniature (~69mm tall, leaping on short black riser peg, right arm open forward, left arm extended holding horizontal pink Beam Saber, cleanly centered inside ONE 48x42mm molded black hexagonal base) onto the official GM01 sandy-brown hex grid mat (~54mm map hexes). Softly out-of-focus in the upper-mid background sits the exact official Bandai "GUNDAM ASSEMBLE STARTER SET 01 [ST01]" box matching the uploaded box cover reference (red/white/yellow "START HERE!!" box — NEVER invent fake box names). Foreground-right beside the hex mat: two glossy 20mm amber/red 10-sided D10 dice (~1/3 MS height, STRICTLY D10, NO D6/D20) and official orange/yellow TO01 acrylic tokens. SOLO miniature only — ZERO other miniatures on the board. Clean dark-toned background headroom in upper third (Band 1) and clean mat foreground in lower third (Band 3).
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.
- **Phase 3B (`Mode: Video -> Frames`, `Omni 1.2 Flash 720p`, `9:16`, `Flow Agent: OFF`):**
  - **Start Frame:** `assets/ep01-v2-visuals/keyframes/ep01-v2-s02-start.jpg`
  - **Video Prompt:**
    > Smooth slow macro camera push-in across the GM01 sandy-brown hex map toward the static painted ST01-U01 RX-78-2 miniature while the adult fingertips gently release its black hexagonal base and pull slightly back. Soft warm desk-lamp reflections glide across the painted plastic edges and blurred official ST01 Starter Set box behind. Realistic tabletop macro photography, shallow depth of field, 9:16 vertical.
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.

---

### `S03` — Honest Flaws (Unpainted Grey `ST01-U01` + `26 mm` 10-Baht Coin + Cardboard Terrain + Nippers)
- **Status:** `downloaded_and_qa_passed` (`assets/ep01-v2-visuals/clips/ep01-v2-s03.mp4`)
- **Phase 3A (`Mode: Image`, `9:16`, `Nano Banana 2.1`):**
  - **Attached Refs (`Uploads`):** `01-st01_u01_rx78.jpg`, `08-st01_unpainted.jpg`
  - **Keyframe Prompt:**
    > Photorealistic 9:16 vertical overhead-angled hobby-desk macro photograph (NO text overlays, NO watermarks). Center middle third (Band 2) on a green hobby cutting mat under warm desk-lamp light: ONE unpainted matte-grey plastic ST01-U01 RX-78-2 Gundam miniature (~69mm tall, exact leaping pose on short black riser peg holding horizontal Beam Saber matching the ST01-U01 sculpt in raw unpainted matte grey plastic matching the unpainted reference, cleanly centered on ONE 48x42mm black hexagonal base). Directly beside it sit: (1) a realistic Thai 10-Baht bi-metallic coin (26mm diameter — silver outer ring with brass center, ~38% of miniature height), (2) one folded printed cardboard hexagonal terrain block, and (3) a small unpainted grey plastic model sprue runner beside metal hobby nippers. SOLO miniature only. Clean softly blurred dark hobby-desk background at top (Band 1) and clean green cutting mat foreground at bottom (Band 3).
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.
- **Phase 3B (`Mode: Video -> Frames`, `Omni 1.2 Flash 720p`, `9:16`, `Flow Agent: OFF`):**
  - **Start Frame:** `assets/ep01-v2-visuals/keyframes/ep01-v2-s03-start.jpg`
  - **Video Prompt:**
    > Gentle slow horizontal 15-degree macro camera pan left-to-right across the green hobby cutting mat from the static unpainted grey plastic ST01-U01 RX-78-2 figurine past the 26mm Thai 10-Baht coin, folded cardboard hex terrain block, and grey plastic sprue runner with nippers. Warm desk-lamp highlight glides softly across the matte grey plastic edges. Realistic macro tabletop photography, 9:16 vertical.
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.

---

### `S04` — The Turn + Easy Hex & D10 (`ST01-U01` RX-78-2 vs `ST01-U04` Char's Zaku II)
- **Status:** `downloaded_and_qa_passed_reroll_1` (`assets/ep01-v2-visuals/clips/ep01-v2-s04.mp4`)
- **Phase 3A (`Mode: Image`, `9:16`, `Nano Banana 2.1`):**
  - **Attached Refs (`Uploads`):** `01-st01_u01_rx78.jpg`, `04-st01_u04_chars_zaku.jpg`, `09-gm01_tabletop.jpg`, `10-te01_terrain.jpg`
  - **Keyframe Prompt:**
    > Photorealistic 9:16 vertical three-quarter overhead tabletop photograph (NO text overlays, NO watermarks) on the official GM01 sandy-brown hex grid mat (~54mm map hexes) with TE01 dark rocky hex terrain risers (~35-40mm tall) framing the board edge. Center middle third (Band 2) features EXACTLY TWO painted rigid Bandai miniatures facing each other across 2 hexes, nearly equal in height: (1) Left/Foreground: ST01-U04 Char's Zaku II (~65mm tall, salmon-pink/crimson armor hovering mid-air on center vertical black flight peg aiming dark-gray Zaku Bazooka over right shoulder with both hands, cleanly inside ONE 48x42mm black hex base), with an adult hobbyist's thumb and index fingertips (~17mm wide = ~1/3 of hex base width) pinching Char's Zaku II's black hex base; (2) Right/Midground: ST01-U01 RX-78-2 Gundam (~69mm tall, leaping on short black riser peg holding horizontal pink Beam Saber, cleanly inside ONE 48x42mm black hex base). Foreground-right on the hex mat: two glossy translucent amber & crimson 20mm 10-sided D10 dice (~1/3 MS height — STRICTLY kite-faced 10-sided D10 dice, ZERO D6 or D20!) plus TO01 tokens. EXACTLY 2 miniatures total — ZERO extra background units. Clean darker tabletop headroom at top (Band 1) and clean mat space below (Band 3).
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.
- **Phase 3B (`Mode: Video -> Frames`, `Omni 1.2 Flash 720p`, `9:16`, `Flow Agent: OFF`):**
  - **Start Frame:** `assets/ep01-v2-visuals/keyframes/ep01-v2-s04-start.jpg`
  - **Video Prompt:**
    > Over-the-desk three-quarter overhead shot on the GM01 hex map: the adult hobbyist's thumb and index finger pinch the solid black hexagonal base (~48x42mm) of the rigid Char's Zaku II miniature and smoothly slide the entire rigid plastic figurine forward across two hex tiles toward the static RX-78-2 miniature like a board-game chess piece, while two glossy 20mm 10-sided D10 dice tumble onto the adjacent hex mat. Maintain authentic ~1/360 miniature scale (~65mm Char's Zaku II vs ~69mm RX-78-2, fingertip ~17mm wide). Crisp tabletop lighting, 9:16 vertical.
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.

---

### `S05` — Thai Baht Value + Full 6-Unit `ST01` 3v3 Scale Lineup
- **Status:** `downloaded_and_qa_passed` (`assets/ep01-v2-visuals/clips/ep01-v2-s05.mp4`)
- **Phase 3A (`Mode: Image`, `9:16`, `Nano Banana 2.1`):**
  - **Attached Refs (`Uploads`):** `01-st01_u01_rx78.jpg`, `02-st01_u02_wing_zero.jpg`, `03-st01_u03_barbatos.jpg`, `04-st01_u04_chars_zaku.jpg`, `05-st01_u05_epyon.jpg`, `06-st01_u06_vidar.jpg`, `09-gm01_tabletop.jpg` *(Fallback if Flow limits attachments to 4: `10-te01_terrain.jpg`, `05-st01_u05_epyon.jpg`, `03-st01_u03_barbatos.jpg`, `06-st01_u06_vidar.jpg`)*
  - **Keyframe Prompt:**
    > Photorealistic 9:16 vertical wide-angle tabletop photograph (NO text overlays, NO watermarks). Center middle third (Band 2) on the official GM01 sandy-brown hex map: ALL SIX painted ST01 miniatures arranged in a clear 3v3 face-off across the hex grid, each cleanly centered inside its own 48x42mm black hexagonal base, strictly obeying real Bandai height hierarchy: Left squad = Wing Gundam Zero EW (~67mm tall on vertical flight peg with wide 77mm white feathered wingspan and Twin Buster Rifle), RX-78-2 Gundam (~69mm leaping on short peg with pink Beam Saber), and Barbatos Lupus Rex (low beast crouch ~50mm at head with yellow-gold claws and Tail Blade sweeping up to ~79mm — NO mace!). Right squad = Char's Zaku II (~65mm shortest, on flight peg aiming Bazooka), Gundam Vidar (~93mm visibly taller on high flight peg aiming Handgun), and Gundam Epyon EW (~111mm tallest by far — poised on toe tip raising huge translucent-green vertical Beam Sword ~1.7x taller than Char's Zaku II!). Foreground on the mat: 4 glossy 20mm amber & blue 10-sided D10 dice (STRICTLY D10, ZERO D6/D20) and two fanned 63x88mm card backs (no readable text). Dark warm blurred hobby-room background at top (Band 1) and clean hex mat foreground below (Band 3).
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.
- **Phase 3B (`Mode: Video -> Frames`, `Omni 1.2 Flash 720p`, `9:16`, `Flow Agent: OFF`):**
  - **Start Frame:** `assets/ep01-v2-visuals/keyframes/ep01-v2-s05-start.jpg`
  - **Video Prompt:**
    > Steady, slow camera crane-down and pull-back across the GM01 hex map revealing all six static painted ST01 miniatures facing off 3v3 with authentic height hierarchy from Char's Zaku II up to the towering green Beam Sword of Gundam Epyon EW. Soft warm hobby-lamp reflections shimmer gently across the painted plastic surfaces and glossy 20mm D10 dice in the foreground. Realistic tabletop photography, 9:16 vertical.
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.

---

### `S06` — Soft Friend Close (Dramatic Solo `ST01-U01` RX-78-2 Hero Portrait)
- **Status:** `downloaded_and_qa_passed` (`assets/ep01-v2-visuals/clips/ep01-v2-s06.mp4`)
- **Phase 3A (`Mode: Image`, `9:16`, `Nano Banana 2.1`):**
  - **Attached Refs (`Uploads`):** `01-st01_u01_rx78.jpg`
  - **Keyframe Prompt:**
    > Photorealistic 9:16 vertical warm cinematic tabletop hero portrait (NO text overlays, NO watermarks, NO emojis). Center middle third (Band 2): ONE painted ST01-U01 RX-78-2 Gundam tabletop miniature (~69mm tall, exact leaping pose on short black riser peg, right hand open forward, left arm extended holding horizontal pink Beam Saber, cleanly centered inside ONE 48x42mm molded black hexagonal base) standing dead-center on a dark matte hex grid board. Warm golden hobby-desk lamp rim lighting illuminating the painted plastic armor edges; deep dark blurred hobby-room background with soft bokeh paint bottles in the upper third (Band 1 headroom). Lower-left foreground: two glossy 20mm amber/crimson 10-sided D10 dice (~1/3 MS height, STRICTLY D10, NO D6/D20) softly out of focus. SOLO miniature only — ZERO other miniatures in the background.
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.
- **Phase 3B (`Mode: Video -> Frames`, `Omni 1.2 Flash 720p`, `9:16`, `Flow Agent: OFF`):**
  - **Start Frame:** `assets/ep01-v2-visuals/keyframes/ep01-v2-s06-start.jpg`
  - **Video Prompt:**
    > Smooth, slow macro camera push-in onto the static painted ST01-U01 RX-78-2 miniature centered on the dark matte hex board, with gentle warm golden rim-light reflections gliding across the plastic armor and foreground 20mm D10 dice. Shallow depth of field, warm hobby-desk atmosphere, 9:16 vertical.
    >
    > RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO wing flapping, ZERO anime transformation. Only the camera, lighting reflections, or external objects (human hand sliding the rigid piece by its black hex base, rolling D10 dice, acrylic tokens) may move.
