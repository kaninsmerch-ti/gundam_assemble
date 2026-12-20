# Google Flow Production Plan (Keyframe-First) — EP 04 (`ST01-U03` Gundam Barbatos Lupus Rex)

- **Flow Project Title:** `Gundam Assemble EP04 - Gundam Barbatos`
- **Flow Project URL:** https://flow.google.com/project/ce43e0d1-980f-4ea1-9962-ac5fa22cf592
- **Workflow:** **Keyframe-First (`image-generator` 9:16 Locked Start Keyframes → Side-by-Side Pose/Scale QA → Google Flow `Video -> Frames`, `Flow Agent: OFF`, `Omni 1.2 Flash`, `720p`, `9:16`, `x1` → `1080p Upscaled` 0-credit downloads)**
- **Target Format:** `9:16` Vertical (TikTok / Reels / YouTube Shorts)
- **Autonomy Mode:** `checkpoint` *(**6/6 clips `PASSED_QA`!** Option A re-rolls completed cleanly: `S01` Front-Right 3/4 `PASSED_QA`, `S06` Start→End 65° Turntable `PASSED_QA`. Total Flow credits spent: **`162 credits`** [`132` initial + `30` Option A; `0` credits for `Nano Banana 3` rotated keyframes & `1080p` upscales]; **`426 credits`** remaining on PRO plan. Waiting for user **Gate 3 approval** to start Phase 4.)*
- **Audio Policy:** Ambient tabletop sound effects only (`No dialogue, no speech, no music, no text, no watermarks`). Thai TTS and local FFmpeg `libass` / Edge-headless overlays are layered in Phase 4.
- **Mandatory Rules (`AGENTS.md` + `database/miniature_scale_reference.md`):**
  1. **Uploads/Images ONLY (NEVER `Characters`):** Never upload miniatures or keyframes into Flow's `Characters` tab.
  2. **Keyframe-First `Video -> Frames`:** Always place the QA-approved `9:16` Start Keyframe into Flow's `Start` slot (`Video -> Frames`).
  3. **Zero-Character-Action Verb Policy + Rigid Plastic Statue Lock:** Only camera motion, lighting reflections, or external desk props (human hand sliding intact hex base like a chess piece, rolling 10-sided D10 dice) may move.
  4. **Barbatos Scale & Grounded Stance Calibration:** `~1/360` scale — grounded low beast crouch (`~50 mm` at head, `~79 mm` at diagonal Tail Blade tip × `~60 mm` wide), both feet planted directly on ONE `48×42 mm` black hex base (**ZERO flight peg**).
  5. **3-Frame Pose-Drift QA Gate:** Visually inspect `0% / 50% / 100%` frames of every rendered Flow video clip before keeping or downloading.

---

## Shot List (`S01`–`S06`)

### `S01` — Warning / Mistake Hook (`0:00–0:04` · Actual: `4.01s` · `1080×1920` `24 fps` · `12 credits` [v2 Front-Right 3/4] · Status: **`PASSED_QA`** · Local: `assets/ep04-visuals/clips/ep04-s01.mp4`)
- **Start Keyframe:** `assets/ep04-visuals/keyframes/ep04-s01-rot-start.jpg` (`Nano Banana 3` `0`-credit ~90° Front-Right 3/4)
- **Video Type:** `Frames` (`Start` = `ep04-s01-rot-start.jpg`, `End` = empty) · `9:16` · `Omni 1.2 Flash` · `720p` · `x1`
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 photorealistic macro tabletop video on a hobby desk. A smooth, slow low-angle camera dolly push-in glides across the sandy-brown Gundam Assemble hex map onto the static rigid front-right 3/4 Gundam Barbatos Lupus Rex miniature grounded on its black hexagonal base beside the three glossy crimson and orange acrylic Damage tokens, with shallow depth of field and subtle Tekkadan crimson-red and warm desk-lamp reflections glinting gently across the painted plastic armor edges.

RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact grounded crouched sculpt pose of the Start frame. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO standing upright, ZERO tail blade movement, ZERO claw movement. Only the camera and ambient lighting reflections move. Quiet tabletop room tone only. No dialogue, no speech, no music, no text, no watermarks.
```

---

### `S02` — Stats & 2 Weapons Breakdown (`0:04–0:13` · Actual: `8.00s` · `1080×1920` `24 fps` · `24 credits` · Status: **`PASSED_QA`** · Local: `assets/ep04-visuals/clips/ep04-s02.mp4`)
- **Start Keyframe:** `assets/ep04-visuals/keyframes/ep04-s02-start.jpg` (`ep04_s02_start.jpg`)
- **Video Type:** `Frames` (`Start` = `ep04_s02_start.jpg`, `End` = empty) · `9:16` · `Omni 1.2 Flash` · `720p` · `x1`
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 realistic overhead-angled tabletop gameplay video on the sandy-brown Gundam Assemble hex grid mat. An adult hobbyist's thumb and index finger (~17mm fingertip width) enter smoothly from frame edge, pinch the outer rim of the solid 48x42mm black hexagonal base of the rigid Gundam Barbatos Lupus Rex miniature, and smoothly slide the entire intact black hexagonal base forward across two open hex tiles like a board-game chess piece while the glossy translucent crimson-red and amber 20mm 10-sided D10 dice tumble gently on the adjacent mat. Smooth subtle camera follow with natural warm hobby-desk lighting.

RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact grounded crouched sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO tail blade movement, ZERO claw movement. Only the human hand sliding the intact black hex base, the rolling D10 dice, and subtle camera motion occur. Soft plastic base sliding sound and crisp D10 dice clatter on a game mat. No dialogue, no speech, no music, no text, no watermarks.
```

---

### `S03` — 3 Skills Intro + Berserker Combo + Caveat (`0:13–0:25` · Actual: `10.01s` · `1080×1920` `24 fps` · `30 credits` · Status: **`PASSED_QA`** · Local: `assets/ep04-visuals/clips/ep04-s03.mp4`)
- **Start Keyframe:** `assets/ep04-visuals/keyframes/ep04-s03-start.jpg` (`ep04_s03_start.jpg`)
- **Video Type:** `Frames` (`Start` = `ep04_s03_start.jpg`, `End` = empty) · `9:16` · `Omni 1.2 Flash` · `720p` · `x1`
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 photorealistic macro tabletop video on a sandy-brown hex grid battle mat. A smooth, slow 15-degree camera arc orbits gently around the static rigid Gundam Barbatos Lupus Rex miniature beside the painted TE01 rocky hex terrain pillar, yellow triangular TO01 Energy token, and crimson/orange octagonal Damage tokens, with a subtle shallow rack focus shifting from the foreground Energy and Damage tokens onto the static Gundam Barbatos Lupus Rex miniature.

RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact grounded crouched sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO tail blade movement, ZERO claw movement. Only the camera and subtle warm hobby-desk light reflections move. Quiet tabletop room tone only. No dialogue, no speech, no music, no text, no watermarks.
```

---

### `S04` — Card Spotlight Backdrop (`0:25–0:34` · Actual: `8.00s` · `1080×1920` `24 fps` · `24 credits` · Status: **`PASSED_QA`** · Local: `assets/ep04-visuals/clips/ep04-s04.mp4`)
- **Start Keyframe:** `assets/ep04-visuals/keyframes/ep04-s04-start.jpg` (`ep04_s04_start.jpg`)
- **Video Type:** `Frames` (`Start` = `ep04_s04_start.jpg`, `End` = empty) · `9:16` · `Omni 1.2 Flash` · `720p` · `x1`
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 moody tabletop macro video over the cosmic blue-indigo GM02 space hex battle mat. A very smooth, slow top-down camera push-in with gentle shallow depth-of-field drift glides toward the static rigid Gundam Barbatos Lupus Rex miniature centered inside its single black hexagonal base, while subtle cool-blue and warm-gold ambient desk light glints across the painted plastic edges.

RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact grounded crouched sculpt pose of the Start frame / official Bandai reference. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO tail blade movement, ZERO claw movement. Only the camera and subtle ambient lighting reflections move. Quiet tabletop room tone only. No dialogue, no speech, no music, no text, no watermarks.
```

---

### `S05` — 24 VP IBO + Zeon Rush Team (`0:34–0:42` · Actual: `8.00s` · `1080×1920` `24 fps` · `24 credits` · Status: **`PASSED_QA`** · Local: `assets/ep04-visuals/clips/ep04-s05.mp4`)
- **Start Keyframe:** `assets/ep04-visuals/keyframes/ep04-s05-start.jpg` (`ep04_s05_start.jpg`)
- **Video Type:** `Frames` (`Start` = `ep04_s05_start.jpg`, `End` = empty) · `9:16` · `Omni 1.2 Flash` · `720p` · `x1`
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 photorealistic tabletop macro video on the dark blue-indigo GM02 space hex battle mat. A steady, smooth straight-in center camera push-in glides forward with subtle shallow rack focus shifting from the two glossy foreground 20mm 10-sided D10 dice onto the static rigid triangle of three Gundam Assemble miniatures (front-center crouched Barbatos Lupus Rex, back-left tall Gundam Vidar on flight peg, back-right Char's Zaku II on flight peg) beside the painted TE01 rocky terrain pillar.

RIGID PLASTIC STATUE LOCK: All three Gundam Assemble miniatures are solid, glued, one-piece non-articulated plastic tabletop figurines permanently frozen in the exact sculpt poses of the Start frame / official Bandai references. ZERO joint bending, ZERO limb movement, ZERO head turning, ZERO weapon re-aiming, ZERO tail movement, ZERO flight-peg flexing. Only the smooth camera push-in, shallow focus shift, and subtle desk lamp reflections move. Quiet tabletop room tone only. No dialogue, no speech, no music, no text, no watermarks.
```

---

### `S06` — A-TIER Verdict Portrait (`0:42–0:48` · Actual: `6.02s` · `1080×1920` `24 fps` · `18 credits` [v2 Start→End 65° Studio Turntable] · Status: **`PASSED_QA`** · Local: `assets/ep04-visuals/clips/ep04-s06.mp4`)
- **Start → End Keyframes:** `Start` = `assets/ep04-visuals/keyframes/ep04-s06-start.jpg` → `End` = `assets/ep04-visuals/keyframes/ep04-s06-rot-end.jpg` (`Nano Banana 3` `0`-credit non-mirrored front-3/4 view)
- **Video Type:** `Frames` (`Start` + `End` locked) · `9:16` · `Omni 1.2 Flash` · `720p` · `x1`
- **Flow `Video -> Frames` Prompt:**
```text
Vertical 9:16 studio tabletop portrait video. A smooth, steady horizontal turntable camera orbit glides 65 degrees around the frozen static rigid Gundam Barbatos Lupus Rex miniature grounded on its single 48x42mm black hexagonal base atop the dark matte charcoal hex battle mat (keeping the entire miniature and its full black hexagonal base completely visible inside frame from start to end), while warm key light and Tekkadan crimson-red and golden bokeh rim highlights shimmer softly across the painted plastic armor edges.

RIGID PLASTIC STATUE LOCK: The Gundam Assemble miniature is a solid, glued, one-piece non-articulated plastic tabletop figurine permanently frozen in the exact grounded crouched sculpt pose of the Start and End frames. ZERO joint bending, ZERO limb movement, ZERO standing upright, ZERO head turning, ZERO tail blade movement, ZERO claw movement. Only the smooth turntable camera orbit and ambient bokeh shimmer move. Quiet tabletop room tone only. No dialogue, no speech, no music, no text, no watermarks.
```
