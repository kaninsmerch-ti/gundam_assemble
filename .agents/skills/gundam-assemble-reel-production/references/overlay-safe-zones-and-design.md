# Cross-Platform 9:16 Safe Zones & Editorial Overlay Design Guide

Standard reference for **1080 × 1920 px (9:16 vertical)** overlays across **Instagram Reels** (including **4:5 Feed** & **3:4 Profile Grid** crops), **TikTok**, and **YouTube Shorts**. All Canva designs, HTML HUD PNGs, and FFmpeg overlays MUST obey these bounds and editorial styling rules.

---

## 1. Platform-by-Platform Danger Zones (Where NOT to Put Overlays)

All coordinates are on a **1080 × 1920 px** canvas (`X = 0..1080` left-to-right, `Y = 0..1920` top-to-bottom):

| Platform | Top Danger Zone | Bottom Danger Zone | Left Margin | Right Rail Danger Zone | Extra Crop / UI Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Instagram Reels** | `Y: 0–269 px` (Header, camera, tabs) | `Y: 1248–1920 px` (`672 px` strict ad / `~420 px` organic captions + audio + handle) | `X: 0–65 px` | `X: 960–1080 px` (`120 px` engagement icons) | **4:5 Feed crop** (`1080×1350`) slices **top `0–285 px`** & **bottom `1635–1920 px`**. **3:4 Profile Grid crop** (`1080×1440`) slices **top `0–240 px`** & **bottom `1680–1920 px`**. |
| **TikTok** | `Y: 0–240 px` (Following / For You / Search) | `Y: 1260–1920 px` (`660 px` strict ad / `~480 px` organic captions + sound + Yellow Basket) | `X: 0–80 px` (`120 px` strict ad) | `X: 920–1080 px` (`120–160 px` engagement rail; lower-right `Y > 840` heavily occupied) | TikTok Shop Yellow Basket & multi-line captions push upward into `Y: 1350+`. |
| **YouTube Shorts** | `Y: 0–288 px` (Search, Cast, Menu) | `Y: 1248–1920 px` (`672 px` strict ad / `~450 px` organic channel / Subscribe / title / sound) | `X: 0–48 px` | `X: 888–1080 px` (`192 px` Like / Dislike / Comment / Share / Remix rail) | Widest right-side icon rail (`192 px`) of all three platforms. Also avoid **`Y > 1340` bottom-left** where YouTube Shopping's `"View products"` pill collides with YouTube's native auto-CC box (observed on `@TheGameRoomStudio`). |

---

## 2. Combined Universal Cross-Platform Safe Zone (`1080 × 1920`)

When publishing **one** master `1080 × 1920` video file natively to IG Reels, TikTok, and YouTube Shorts simultaneously:

### Strict "DO NOT PLACE" Zones
- **Top Danger Zone:** `Y: 0–288 px` — Never place hooks, pills, titles, or logos here.
- **Bottom Danger Zone:** `Y: 1340–1920 px` (organic max; `1248–1920 px` strict ad-safe) — Never place stat cards, subtitles, or CTAs here.
- **Right Rail Danger Zone:** `X: 880–1080 px` (`200 px` clearance) — Never let text, badges, or cards extend into the right-hand button column.
- **Left Bezel Margin:** `X: 0–80 px` — Keep text and cards clear of curved mobile screen edges and TikTok's left margin.

### 3 Safe Layout Bands (Where Overlays SHOULD Go)

```text
+-------------------------------------------------------+  Y = 0
|  DO NOT PLACE: Platform Headers & IG 4:5 Crop (0-288) |
+-------------------------------------------------------+  Y = 290
|  BAND 1 — UPPER HOOK / TITLE ZONE                     |
|  Y: 290-465 px  |  X: 80-880 px (or X: 80-900 px)     |
|  Borderless 2-line headline + 1 accent keyword        |
+-------------------------------------------------------+  Y = 470
|                                                       |
|  BAND 2 — CENTER HERO MINIATURE STAGE                 |
|  Y: 470-1080 px                                       |
|  100% CLEAR — ZERO text, boxes, or icons over mini!   |
|                                                       |
+-------------------------------------------------------+  Y = 1090
|  BAND 3 — LOWER-MID CALLOUT / SUBTITLE ZONE           |
|  Y: 1090-1330 px (ad-safe <= 1248 px) | X: 80-880 px  |
|  Max 1 sleek translucent frosted pill (1-2 lines)     |
+-------------------------------------------------------+  Y = 1340
|  DO NOT PLACE: Captions, Handle, Audio, Basket,       |
|  Nav Bar & IG 4:5 Bottom Crop (1340-1920 px)          |
+-------------------------------------------------------+  Y = 1920
  [Left 0-80px]                         [Right 880-1080px]
```

| Band | Exact Coordinates (`1080×1920`) | Purpose & Rules |
| :--- | :--- | :--- |
| **Band 1: Upper Hook / Title** | `Y: 290–465 px` · `X: 80–880 px` (max `900 px`) | Primary 3-second hook or scene title. Clears all 3 platform headers AND survives IG `4:5` Feed & `3:4` Profile Grid crops. |
| **Band 2: Center Miniature Stage** | `Y: 470–1080 px` | Dedicated clean stage for the *Gundam Assemble* miniature(s) and dice/board action. **Zero overlays or darkened boxes.** |
| **Band 3: Lower-Mid Callout** | `Y: 1090–1330 px` (`<= 1248 px` for strict ad-safe) · `X: 80–880 px` | Compact stat chips, Pros/Cons, card callouts, or burned-in subtitle beats. Max height `~220–240 px`; **never** extend below `Y = 1330 px`. |

---

## 3. Professional Editorial Overlay Standards (Lessons Learned from EP 02)

### Why EP 02's Overlays Looked Amateur (Anti-Patterns to Avoid)
1. **Top HUD Placed in the Header Danger Zone (`Y = 72 px`):** Buried underneath IG Reels / TikTok / YouTube Shorts top navigation bars and chopped off on IG `4:5` Feed and `3:4` Profile Grid previews.
2. **Lower Card Colliding with Bottom & Right UI (`Y ~ 1190–1550 px`, `X = 918 px`):** Extended well below `1330 px` into native captions/handles and crossed into YouTube Shorts' `192 px` right button rail (`X >= 888 px`).
3. **Chunky Nested PowerPoint Boxes & Muddy Gray Scrims:** Solid dark rectangles with thick `7 px` crimson sidebars, `2 px` amber borders, nested inner gray stat boxes, and heavy `360 px` / `860 px` gray gradient scrims made the video look like a static slide deck instead of native creator video.
4. **Windows System Fonts & Raw Color Emojis:** `Leelawadee UI` / `Tahoma` fallback lacks modern editorial Thai weight contrast, and raw Segoe color emojis (`🔥 🃏 🤝 🏆`) render inconsistently and look cheap compared to clean typographic badges.
5. **Wall-of-Text Density:** 4 stacked data rows frozen on screen at once forced mobile viewers to pause-and-read instead of glancing in `< 1.5 seconds`.

### Modern Editorial Overlay Rules (Mandatory for EP 03+ & Any Remasters)

| Element | Do This (Broadcast / Pro Creator Standard) | Never Do This (Amateur Slide-Deck Trap) |
| :--- | :--- | :--- |
| **Thai Typography** | Use **`Kanit`**, **`Prompt`**, or **`IBM Plex Sans Thai`** (Bold/ExtraBold for hooks, Medium/SemiBold for callouts) in Canva, HTML/Edge renders, and captions. | Never use `Leelawadee UI`, `Tahoma`, or thin body fonts. |
| **Icons & Accents** | Use clean SVG/vector micro-icons or crisp typographic pill tags (`STEP 01`, `PROS`, `CONS`, `S-TIER`). | Never bake raw OS color emojis (`🔥`, `🃏`, `🤝`, `🏆`) into rendered overlay PNGs. |
| **Upper Hook (Band 1)** | **Borderless text directly over footage:** Pure white (`#FFFFFF`) bold headline with **1 highlighted accent keyword** (`#F5B841` gold or `#FF5A52` crimson) + clean multi-layer drop shadow (`0 4px 18px rgba(0,0,0,0.88)`). | Never wrap the upper headline in a rectangular box or add heavy muddy gray full-width scrim bars. |
| **Lower-Mid Callout (Band 3)** | At most **1 sleek frosted translucent pill** (`background: rgba(10, 12, 16, 0.62)`, `backdrop-filter: blur(10px)`, `border: 1px solid rgba(255,255,255,0.14)`, `border-radius: 14px`) — or borderless kinetic text with shadow. | Never use nested box-inside-box dashboard tables, `7px` thick neon left borders, or solid opaque black panels. |
| **Micro-Copy Density** | **Band 1:** Max **2 short lines** (`3–6 words` per line). **Band 3:** Max **1–2 scannable lines or 3 compact chips** readable in `< 1.5s` on mute. | Never stack 4 full-sentence rows on screen at the same time. |
| **Safe-Zone QA Check** | Inspect every overlay / Canva page against the Universal Safe Zone (`Y: 290–465` and `Y: 1090–1330`, `X: 80–880`) before **Gate 4** approval. | Never guess margins by eye or place elements above `Y = 290` or below `Y = 1330`. |

### 3B. Researched Mobile Overlay Typography Scale (`1080×1920` + Thai Optical Sizing)

On `1080 × 1920 px` vertical video viewed on phones at arm's length, global TikTok / Reels / Shorts benchmarks recommend **`64–85+ px`** (~4–7% of frame height) for scroll-stopping hooks, **`42–60 px`** (~3–4% of frame height) for primary spoken captions, **`72–96 px`** for 1–3 word punch beats, and a hard minimum of **`28 px`** for secondary labels so feed compression never blurs letters.

Because Thai typography (`Kanit`, `Prompt`) reserves ~25–30% of its em-square height for above-vowels (`ิ ี ึ ื ั`), tone marks (`่ ้ ๊ ๋`), and below-vowels (`ุ ู`), `libass` `Fontsize` measures the full Thai em-box (`62` in `libass` ≈ `~46 px` CSS/Canvas optical cap-height). Inside our **`800 px`** Universal Safe Band (`X: 80–880 px`), use these **verified Thai pixel & `libass` targets**:

| Overlay Role | Global Latin Benchmark (CSS px) | Thai CSS / Edge-PNG Target | `libass` `.ass` Fontsize Target | Contrast & Line Guardrails |
| :--- | :--- | :--- | :--- | :--- |
| **Band 1: `Hook Title` (Scroll-Stopper)** | `64–85+ px` (~5–7% height) | **`58–68 px`** (`Kanit ExtraBold`, `lineSpacing: 1.00`) | *N/A (Edge PNG)* | `boxWidth: 790`, `stroke: 3.0 px`, heavy dark drop shadow. Max 2 lines; holds Frame `0` instantly (`0 ms` fade). |
| **Climax / Punch Word** *(1–3 words, Hormozi / Verdict)* | `72–96 px` | **`64–74 px`** (`Kanit ExtraBold`) | **`74–80 px`** (`SubClimax`, default `76`) | `Outline: 6.0`, `Shadow: 3.5`; reserve for **1–2 hero beats per Reel** (`S-TIER!`, `7 เต๋า!`, `ฟรี Dash!`). |
| **Band 3: Spoken Captions** *(Borderless / Karaoke / Typewriter)* | `42–60 px` (~3–4% height) | **`44–50 px`** (`Prompt SemiBold`) | **`60–64 px`** (`SubLine`, default `62`) | `Outline: 5.0`, `Shadow: 3.0`; max **1–2 lines**, **`3–6` Thai words/line** (`25–35` chars/line). |
| **Band 3: Pill-Box Captions** *(Ali Abdaal / TikTok Box)* | `42–54 px` | **`40–46 px`** (`Prompt SemiBold`) | **`56–60 px`** (`SubBox`, default `58`) | `BorderStyle: 3`, translucent dark charcoal fill `&H440A0C10` (~73% opaque), `Outline: 16.0` padding, `Shadow: 0`. Best over bright mats/cards. |
| **Band 1: `Hook Sub` / Band 3: `Callout Copy`** | `36–48 px` | **`32–38 px`** (`Prompt SemiBold`) | — | `boxWidth: 750–790`, strictly **max 2 lines** verified via `bounds().lines`. Hard floor `>= 28 px`. |
| **Secondary Tags / Pill Labels** *(`PROS`, `STEP 01`)* | `28–36 px` | **`28–30 px`** (`Prompt SemiBold`) | — | Clean typographic pill; zero raw OS color emojis (`>= 28 px` floor). |

- **Thai Font Pairing Standard:**
  - **Primary Pair (bundled in `assets/fonts/`):** **`Kanit ExtraBold` / `Kanit Bold`** (Band 1 hooks & `SubClimax` punch words — bold, angular mecha energy) + **`Prompt SemiBold`** (Band 3 continuous spoken captions — geometric clarity on small mobile screens).
  - **Optional Alternatives:** **`LINE Seed Sans TH`** (warm, casual storytelling/unboxing) and **`Noto Sans Thai`** / **`IBM Plex Sans Thai`** (spec-heavy data or rule guides).

> **Mandatory Mobile Readability Check:** Never ship `< 28 px` text on `1080×1920`. Always verify `bounds().lines` in `run_script` `plan` AND inspect rendered `capture` / QA sheets (roughly ~33% scale at arm's length) before Gate 4.

### 3C. Overlay Motion & Micro-SFX Standards (`Snappy 150–250 ms` Rule)

Top-performing Reels, TikTok, and Shorts creators animate overlays with **snappy micro-motion (`150–250 ms` / `5–8 frames` at `30 fps`)** rather than leaving every element completely flat or using slow PowerPoint transitions:

| Overlay Role | Recommended Entrance / Exit | Duration (`30 fps`) | Why & Guardrails |
| :--- | :--- | :---: | :--- |
| **Frame 1 Hook (`S01`, `0:00`)** | **Hard Cut / Instant (`opacity: 1` at Frame 0)** *(or ultra-fast `4f` scale `0.94 → 1.0`)* | **`0 ms`** (`0 frames` fade) | Feed viewers decide in `1–2s`; never fade Frame 1 from black/empty. |
| **Scene Headlines (`S02–S06`)** | **Micro Slide-Up (`12–18 px`) + Fast Fade** (`ease_out`) | **`150–250 ms`** (`5–8 frames`) | Signals a beat change without visual lag. **Never** exceed `300 ms` (`> 9 frames`) or slide across the screen. |
| **Climax / Verdict Highlight (`S-TIER`, Power Numbers)** | **Snappy Pop / Scale** (`0.88 → 1.04 → 1.0`) | **`120–200 ms`** (`4–6 frames`) | High-retention pattern interrupt. Reserve for **1–2 hero beats per Reel** so viewers do not get eye fatigue. |
| **Callout Pills / Beat Tags / Subtitles** | **Hard Cut on Beat** or **Fast Fade + Short Lift** + **Clean Exit** | **`0–160 ms`** (`0–5 frames`) | Must disappear cleanly (`4–5 frames` fade-out) the instant a beat ends so stale text never collides with new topics. |
| **Micro-SFX Layer (`SFX` Audio Track)** | Short `Whoosh`, `Pop/Click`, or soft `Impact/Thud` synced to card/verdict frames | **`50–150 ms`** (`-14` to `-18 dB`) | Subtle sound cues double perceived edit polish and anchor eye transitions on visual swaps (e.g., S04 card deck or S06 Verdict). |

- **Word/Chunk Pacing Metrics:** Aim for **`300–600 ms` per spoken word chunk** (`1.5–3.2 s` per phrase cue) so captions track speech cadence without cognitive lag.
- **80/20 Emphasis Budget:** Keep ~80% of captions in one consistent, calm/readable rhythm (`karaoke_highlight`, `read_along`, or `typewriter`) and save loud `climax` / `SubClimax` pops for **1–2 peak moments per Reel** to avoid eye fatigue and keep viewers' focus on the miniatures.
- **Banned Motion Anti-Patterns:** Slow `> 300 ms` fades/slides, 360° spins, slow per-character crawls, excessive glitch presets, or animating primary headlines and secondary body copy with identical bouncy energy.

---

### 3D. Animated Spoken Captions & Text Motion Recipes (Industry Standard + Local `$0`)

#### 6 Proven Social Media Text Display Archetypes (How Top Clips Show Text)

Across TikTok, IG Reels, and YouTube Shorts, dynamic text lifts completion rates by anchoring sound-off viewers without cluttering the miniature stage:

| Archetype (`render_reel.py`) | How Text Is Displayed | Best Use Case (Gundam Assemble) | Guardrails |
| :--- | :--- | :--- | :--- |
| **`soft_typewriter`** *(Smooth 2-Layer Chunk Fade-In — Default `chunk_fade_ms: 120`)* | Spoken chunks stay steady on **Layer 0** (`#FFFFFF`) while each new Thai chunk **gradually fades in (`120 ms`) in gold (`#F5B841`)** on **Layer 1** (`\3a&HFF&\4a&HFF&` over `SubBox` to prevent box double-darkening). Frame `0.00s` displays Chunk 1 instantly (`0 ms` fade when `anim: "frame0"`). | **High-Retention Storytelling & Unit Reviews** — gentle progressive reveal that keeps viewers reading word-by-word without harsh popping or empty Frame-0 screens. | Keep first chunk recognizable (`>= 2` words on `frame0`), never split mid-Thai syllable, and match `SubBox` Layer-1 `\3a&HFF&\4a&HFF&`. |
| **`karaoke_highlight`** *(Active-Word Highlight — CapCut / Submagic baseline)* | Full 1–2 line phrase stays **locked in place**; only the currently spoken word/chunk lights up in gold (`#F5B841`) while inactive chunks stay crisp white. | **Unit Reviews & Fast Combos** — zero layout jump, easy eye tracking on mute. | Keep `<= 2` lines; strip competing colors from inactive words so the active beat pops clearly. |
| **`read_along`** *(Dim-to-Bright Read-Along — Ali Abdaal editorial style)* | Full phrase stays **locked in place**; spoken & active chunks are full brightness (with gold on active chunk) while upcoming words stay dimmed (`~47%` opacity, `{\1a&H88&}`). | **Rules, Tactics & Explainer Reels** — calm, authoritative pacing without frantic flashing. | Combine with `SubBox` over bright backgrounds so dimmed words stay readable (use `\1a` so `SubBox` stays uniform). |
| **`typewriter`** *(Word-Chunk Typewriter Reveal)* | Intact Thai word chunks appear cumulatively (`{\alpha&HFF&}` hides untyped chunks so centering never jumps). | **Storytelling Hooks & Punchlines** — builds curiosity beat-by-beat. | Never split mid-Thai syllable; align chunks to `silencedetect` speech rhythm. |
| **`rapid_pop`** *(1–3 Word Punch Pop — Hormozi / Kallaway style)* | Flashes only `1–3` words per `0.4–1.0 s` beat at center Band 3 with `82% → 110% → 100%` scale pop + color emphasis. | **High-Energy Hooks or 1–2 Climax Beats** (`S-TIER!`, `7 เต๋า!`). | **Never** run nonstop over complex miniature demos (causes eye fatigue and obscures context). |
| **`pill_box`** *(`style: "SubBox"` — TikTok Native / Editorial Box)* | Translucent dark charcoal pill box behind captions (`BorderStyle: 3`, `&H440A0C10`, `Outline: 16.0`). | **Over Bright Tabletop Mats, White Gunpla, or Card Spreads** (`S04`). | Pair with `karaoke_highlight`, `read_along`, or `pop`; verify Thai tone marks sit cleanly inside padding. |
| **`blur_snap`** *(`anim: "blur_snap"` — Iman Gadzhi 2025–2026 Aesthetic)* | Phrase snaps from soft blur (`\blur6`, `94%` scale) into razor-sharp focus (`\blur0`, `100%`) in `160 ms`. | **Sleek Showcase & Editorial Verdicts** — cinematic polish without bouncy "guru" hype. | Keep transition `<= 180 ms` so first word is immediately legible. |

#### How Creators & Programmatic Pipelines Render Animated Text

| Approach / Tool | How Text Is Animated | Best Use Case | Trade-offs |
| :--- | :--- | :--- | :--- |
| **Editing / AI Apps** *(CapCut, Premiere, Submagic, Captions.ai, OpusClip)* | Built-in auto-caption presets ("Hormozi Pop", active-word bounce, Ali Abdaal box) | Manual desk edits or fast talking-head clips | Manual UI step or paid subscription; less deterministic for automated pipelines |
| **FFmpeg `libass` (`.ass` + `HarfBuzz`)** *(Recommended `$0` Local Engine)* | Vector text rendered per frame (`30 fps`) with `\fscx`/`\fscy`/`\t` pop-overshoot, `\blur`, `\move`, `\fad`, `BorderStyle: 3` box, and inline BGR color highlights | **Phrase-synced Band 3 spoken captions** (`1.5–3.5s` beats) in local Python renders | Requires exact `.ass` coordinate setup (`PlayResX: 1080`, `PlayResY: 1920`) and BGR hex colors |
| **HyperFrames / Remotion / Playwright** *(HTML/CSS/JS)* | CSS keyframes, springs, GSAP, Tailwind pills rendered via headless Chromium | Complex animated UI cards, multi-layer springs, animated badges | Higher CPU/memory overhead; requires Node/Chromium runtime |
| **Edge-Headless PNG + FFmpeg `overlay`** | Pre-rendered transparent RGBA PNGs animated with FFmpeg `overlay` `x`/`y` expressions & `fade` alpha | **Band 1 scene titles**, **Band 2 Bandai card spotlights** (`S04`), and static HUDs | Supports translate + alpha fade only (not per-phrase 30 fps scale bounce without heavy per-frame scaling) |

#### Recommended Hybrid Architecture (`$0` Local)
1. **Band 1 (`Y: 292–460`) & Band 2 (`S04` Official Cards):** Keep crisp **Edge-headless PNGs** (or Layer 0 `.ass`) for borderless scene titles and official Bandai Tactics card layouts.
2. **Band 3 (`Y: 1125–1310`, `X: 85–875` — Borderless or `SubBox` Spoken Subtitles):** Burn **phrase-synced animated `.ass` subtitles via FFmpeg `libass`** (`\an5\pos(480,1215)`), replacing bulky static info slabs on `8–12s` scenes so miniatures stay unobstructed while muted viewers track every spoken beat.

#### `render_reel.py` Manifest Config (`ass_defaults` & Per-Cue Overrides)
Set episode defaults at the top level of `<ep>-manifest.json` via `"ass_defaults"` and override any single cue inside `ass_subs`:
```json
"ass_defaults": {
  "display_mode": "soft_typewriter",
  "style": "SubBox",
  "anim": "pop",
  "highlight_color": "&H0041B8F5&",
  "chunk_fade_ms": 120,
  "pos": [480, 1215]
}
```
- `display_mode`: `"soft_typewriter"` | `"karaoke_highlight"` | `"read_along"` | `"typewriter"` | `"rapid_pop"`
- `chunk_fade_ms`: `120` (default fade-in duration in ms per new chunk for `"soft_typewriter"`)
- `style`: `"SubLine"` (`62 px` `Prompt SemiBold` outline) | `"SubBox"` (`58 px` `Prompt SemiBold` translucent box) | `"SubClimax"` (`76 px` `Kanit ExtraBold` punch words)
- `anim`: `"frame0"` | `"pop"` | `"climax"` | `"slide_up"` | `"blur_snap"` | `"none"`

#### Verified FFmpeg `libass` Animation Presets (`PlayResX: 1080`, `PlayResY: 1920`)
- **Styles (`[V4+ Styles]`):**
  ```ass
  Style: SubLine,Prompt SemiBold,62,&H00FFFFFF,&H000000FF,&H00000000,&H99000000,0,0,0,0,100,100,0,0,1,5.0,3.0,5,85,205,0,1
  Style: SubBox,Prompt SemiBold,58,&H00FFFFFF,&H000000FF,&H440A0C10,&H440A0C10,0,0,0,0,100,100,0,0,3,16.0,0.0,5,85,205,0,1
  Style: SubClimax,Kanit ExtraBold,76,&H00FFFFFF,&H000000FF,&H00000000,&HAA000000,0,0,0,0,100,100,0,0,1,6.0,3.5,5,85,205,0,1
  ```
- **Subtle Editorial Pop (Default — `190 ms`, `86% → 107% → 100%`):**
  ```ass
  {\an5\pos(480,1215)\fscx86\fscy86\t(0,95,\fscx107\fscy107)\t(95,190,\fscx100\fscy100)\fad(35,55)}
  ```
- **Frame-0 Instant Hook (`S01` Beat 1 — `0 ms` opacity fade):**
  ```ass
  {\an5\pos(480,1215)\fscx95\fscy95\t(0,120,\fscx100\fscy100)}
  ```
- **Blur-Snap Reveal (`160 ms` — Iman Gadzhi / Editorial):**
  ```ass
  {\an5\pos(480,1215)\blur6\fscx94\fscy94\t(0,160,\blur0\fscx100\fscy100)\fad(45,60)}
  ```
- **Micro Slide-Up (`180 ms`):**
  ```ass
  {\an5\move(480,1235,480,1215,0,180)\fad(80,60)}
  ```
- **Climax Keyword Pop (`SubClimax` — `180 ms`):**
  ```ass
  {\an5\pos(480,1215)\fscx82\fscy82\t(0,90,\fscx110\fscy110)\t(90,180,\fscx100\fscy100)\fad(30,55)}
  ```
- **Active-Word Karaoke Highlight (`display_mode: "karaoke_highlight"`):**
  ```ass
  Dialogue: 0,0:00:00.00,0:00:00.90,SubLine,,0,0,0,,{\an5\pos(480,1215)}{\c&H0041B8F5&}เปิด Checkmate{\c&H00FFFFFF&} ยิง Bazooka\Nติดคริแรงขึ้น +2
  Dialogue: 0,0:00:00.90,0:00:01.90,SubLine,,0,0,0,,{\an5\pos(480,1215)}เปิด Checkmate {\c&H0041B8F5&}ยิง Bazooka{\c&H00FFFFFF&}\Nติดคริแรงขึ้น +2
  ```
- **Dim-to-Bright Read-Along (`display_mode: "read_along"`):**
  ```ass
  Dialogue: 0,0:00:00.00,0:00:00.90,SubBox,,0,0,0,,{\an5\pos(480,1215)}{\1a&H00&}{\c&H0041B8F5&}ตัวนี้เลือดแค่ 12{\c&H00FFFFFF&}{\1a&H88&}\Nไม่ใช่ตัวแทงค์ครับ
  Dialogue: 0,0:00:00.90,0:00:02.00,SubBox,,0,0,0,,{\an5\pos(480,1215)\fad(0,55)}{\1a&H00&}ตัวนี้เลือดแค่ 12\N{\c&H0041B8F5&}ไม่ใช่ตัวแทงค์ครับ{\c&H00FFFFFF&}
  ```
- **Thai-Safe Word-Chunk Typewriter Reveal (`display_mode: "typewriter"`):**
  ```ass
  Dialogue: 0,0:00:00.00,0:00:00.55,SubLine,,0,0,0,,{\an5\pos(480,1215)}ถ้าเอา {\alpha&HFF&}{\c&H0041B8F5&}Char's Zaku II{\c&H00FFFFFF&}\Nใน Gundam Assemble
  Dialogue: 0,0:00:00.55,0:00:01.45,SubLine,,0,0,0,,{\an5\pos(480,1215)}ถ้าเอา {\c&H0041B8F5&}Char's Zaku II{\c&H00FFFFFF&}{\alpha&HFF&}\Nใน Gundam Assemble
  Dialogue: 0,0:00:01.45,0:00:03.00,SubLine,,0,0,0,,{\an5\pos(480,1215)\fad(0,55)}ถ้าเอา {\c&H0041B8F5&}Char's Zaku II{\c&H00FFFFFF&}\Nใน Gundam Assemble
  ```
- **2-Layer Soft Typewriter Reveal (`display_mode: "soft_typewriter"`, `chunk_fade_ms: 120`):**
  ```ass
  ; SubBox (Frame 0 instant Chunk 1, then Layer 0 steady pill + Layer 1 120ms gold fade-in)
  Dialogue: 0,0:00:00.00,0:00:00.99,SubBox,,0,0,0,,{\an5\pos(480,1215)}{\1a&H00&}{\c&H0041B8F5&}ถ้าเอา Char's Zaku II{\c&H00FFFFFF&}{\1a&HFF&}\Nใน Gundam Assemble วิ่งชนกลางวง
  Dialogue: 0,0:00:00.99,0:00:01.89,SubBox,,0,0,0,,{\an5\pos(480,1215)}{\1a&H00&}ถ้าเอา Char's Zaku II{\1a&HFF&}\Nใน Gundam Assemble วิ่งชนกลางวง
  Dialogue: 1,0:00:00.99,0:00:01.89,SubBox,,0,0,0,,{\an5\pos(480,1215)\3a&HFF&\4a&HFF&\fad(120,0)}{\1a&HFF&}ถ้าเอา Char's Zaku II{\1a&H00&}\N{\c&H0041B8F5&}ใน Gundam Assemble {\c&H00FFFFFF&}{\1a&HFF&}วิ่งชนกลางวง
  ; SubLine (borderless text over dark/blurred backdrop)
  Dialogue: 0,0:00:29.35,0:00:29.74,SubLine,,0,0,0,,{\an5\pos(480,1215)}Crimson Execution: {\alpha&HFF&}ฟรี Dash\Nฟัน Heat Hawk แปะ Fracture TL 0
  Dialogue: 1,0:00:29.35,0:00:29.74,SubLine,,0,0,0,,{\an5\pos(480,1215)\fad(120,0)}{\alpha&HFF&}Crimson Execution: {\alpha&H00&}{\c&H0041B8F5&}ฟรี Dash{\c&H00FFFFFF&}{\alpha&HFF&}\Nฟัน Heat Hawk แปะ Fracture TL 0
  ```

#### Thai Typography & Windows `libass` Guardrails (Verified)
- **Chunk by Spoken Phrase (Never Per-Character):** Break dialogue into **`2–4` words / `1–2` short lines (`1.5–3.5s` per beat)** aligned to `ffmpeg silencedetect` pauses. **Never** animate individual Thai characters or split mid-syllable (`HarfBuzz` needs intact words to place above/below vowels and tone marks cleanly).
- **Exact Internal TTF Family Names:** `libass` reads embedded TTF metadata, not filenames. Use **`Kanit ExtraBold`** (`Kanit-ExtraBold.ttf`) and **`Prompt SemiBold`** (`Prompt-SemiBold.ttf`).
- **ASS Color Format Is BGR (`&HBBGGRR&` / `&HAABBGGRR&`), Not RGB:** `#F5B841` gold = `&H0041B8F5&`, `#FFFFFF` white = `&H00FFFFFF&`, `#FF6B63` crimson = `&H00636BFF&`, translucent pill box = `&H440A0C10`.
- **Verified Windows `imageio_ffmpeg` Filter Syntax:** Escape the drive colon inside single quotes and pass relative `fontsdir=assets/fonts`:
  ```python
  ass_escaped = ass_path.as_posix().replace(":", r"\:")
  vf = f"ass=filename='{ass_escaped}':fontsdir=assets/fonts"
  ```

---

## 4. invideo Implementation Recipe (Verified `1080×1920`)

invideo's `@iv/edit` timeline uses **center-origin coordinates** `(x = X - 540, y = Y - 960)` on a `1080 × 1920` (`30 fps`) canvas:

- **Universal Safe-Zone Horizontal Center (`X: 80..880 px`, width `800 px`):** `x = -60` (use `boxWidth: 750–790` so text stays clear of `X = 80` and `X = 880`).
- **Safe-Zone Ruler Guides (`tl.addGuide`):**
  - Horizontal: `-670` (`Y = 290`), `-495` (`Y = 465`), `130` (`Y = 1090`), `370` (`Y = 1330`)
  - Vertical: `-460` (`X = 80`), `340` (`X = 880`)
- **Band 1 (Upper Hook):**
  - `Hook Title`: `Kanit-ExtraBold.ttf` (`assets/fonts/Kanit-ExtraBold.ttf`), `x: -60`, `y: -602` (`fontSize: 58–66`, 1-line) or `y: -596` (`fontSize: 60–64`, `lineSpacing: 1.00`, 2-line), `boxWidth: 790`, white `#ffffff` with `#f5b841` accent keyword via `.style()`, `stroke: { color: "#000000b8", width: 3.0 }`, `shadow: { color: "#000000f0", blur: 18, offset: [0, 5] }`, followed by `.snapToPixels()`.
  - `Hook Sub`: `Prompt-SemiBold.ttf` (`assets/fonts/Prompt-SemiBold.ttf`), `x: -60`, `y: -520` (1-line title) or `-492` (2-line title), `fontSize: 32–34`, `boxWidth: 790`, `#f1f5f9`, `stroke: { color: "#000000b0", width: 2.0 }`, `shadow: { color: "#000000f0", blur: 12, offset: [0, 3] }`, `.snapToPixels()`.
- **Band 2 Card-Spotlight Clearance (e.g., `S04` Official Tactics Cards):** Place hero cards at `height: 495, x: -60, y: -148` (`Y: 560..1064 px`; tucked side cards at `y: -128`, `scale: 0.72`, `x: -285` / `+165`) so they leave generous clearance above the `Y: 1098 px` top edge of Band 3 Pill.
- **Band 3 (Lower-Mid Frosted Callout):**
  - `Callout Pills`: `addShape("rectangle")`, `x: -60, y: 250, width: 790, height: 224, roundness: 20, fill: "#0a0c10"` with clip `opacity: 0.84` (avoids `shape_alpha_dark` sRGB darkening), `stroke: { color: "#c89a38", width: 1.8 }`.
  - `Callout Tag`: `Prompt-SemiBold`, `x: -60, y: 178, fontSize: 28–30, boxWidth: 750, color: "#f5b841"`, `.snapToPixels()`.
  - `Callout Copy`: `Prompt-SemiBold`, `x: -60, y: 274, fontSize: 36–38, lineSpacing: 1.18, boxWidth: 750, color: "#f8fafc"` (split cleanly with `\n` into max 2 balanced lines; check `bounds().lines <= 2`), `.snapToPixels()`.
- **Motion & Micro-SFX:** Hold `S01` title/sub/pill at full visibility at Frame `0` (`opacity: 1.0` text, `0.84` pill); animate `S02–S06` titles with a crisp `14 px` slide-up (`0..8f`, `ease_out`) + fade (`0..7f`); swap multi-beat Band 3 callouts cleanly in `4–5f`; optionally add a low-level `SFX` audio track (`-14` to `-18 dB`) using local `50–150 ms` whoosh/pop/impact WAVs on key beat cuts.
- **Mandatory Visual QA (`capture` + `social-reel-qa`):** Run `social-reel-qa` (`timeline` mode) with `invideo_invideo:capture` at `0.0` plus 1 mid-scene timestamp per scene (`read_file` on sheet) before Gate 4 user review.

---

## 3E. Repeatable Series Brand Opener & 16:9 Mecha Tech-Grid Bezel (`bezel_16x9`)

Learned from `@TheGameRoomStudio`'s consistent series packaging, adapted strictly to our Universal Cross-Platform Safe Zones (`X: 80–880`, Band 1 `Y: 290–465`, Band 2 `Y: 472–1080`, Band 3 `Y: 1090–1330`):

### 1. Repeatable 2-Line Series Brand Opener (Band 1)
- **Series Eyebrow (`รีวิวยูนิต` / `UNIT REVIEW` / `META GUIDE`):** Cyan `#38BDF8` (`Kanit ExtraBold`, `36–42 px`, heavy dark stroke + drop shadow) anchored at the top of Band 1 (`Y ~ 295 px`), giving instant series recognition across consecutive episodes without touching the `Y < 288 px` platform header danger zone.
- **Hero Unit / Topic Line:** Large `#FFFFFF` / `#F5B841` gold / `#FF5A52` crimson headline (`56–64 px`) directly beneath the eyebrow inside `Y: 290–465 px`, visible at Frame `0.00s` (`0 ms` fade).

### 2. `16:9` Mecha Tech-Grid Bezel (`fit_mode: "bezel_16x9"`)
When featuring `16:9` (or `4:3`) clips—such as a Gundam anime skill callback, official trailer excerpt, or wide overhead 2-player board shot—never leave raw black letterbox bars or stretch-crop the focal unit:
- **Reusable Asset:** `assets/overlays/mecha-tech-bezel-9x16.png` (`1080×1920` RGBA, generated via `.agents/skills/gundam-assemble-reel-production/scripts/generate_mecha_bezel.py`).
- **Exact Geometry:**
  - **Top Panel (`Y: 0–472 px`) & Bottom Panel (`Y: 1080–1920 px`):** Dark-teal metallic mecha tech-grid (`#071A21`–`#0C2B36`) with subtle vertical panel ribs and `#2DD4BF` / `#38BDF8` corner L-brackets.
  - **Center Band 2 Window (`Y: 472–1080 px`, `1080×608 px`):** `100%` transparent cutout (`alpha = 0`), matching exact `16:9` (`1080×607.5`) framing inside Band 2.
  - **Layer Order in `render_reel.py`:** `16:9` media scaled/padded into `Y: 472–1080` → `mecha-tech-bezel-9x16.png` bezel frame → Band 1 PNG title (`Y: 292–460`) → Band 3 `libass` Thai captions (`pos(480, 1215)`).

---

## 3F. Statistical Showdown Motion-HUD Standard (Adapted from `@mathhammershowdowntv` `HZCWxaT2C1w`)

Standard visual system for **`@tk.tabletop` Statistical Analysis / One-Shot Simulation Shorts** (`9:16`, `1080×1920`, `30 fps`, `$0` local HarfBuzz/Chromium + FFmpeg). Modeled directly on the proven layout, typography, pacing, and visual feedback loop of `https://youtube.com/shorts/HZCWxaT2C1w` (`Mathhammer Showdown`), strictly adapted for **Thai readability (`>= 26 px` floor)** and **cross-platform safe zones**:

### 1. Palette Tokens (Obsidian & Warm Gold Theatre Arena)
| Token | Hex | Role |
| :--- | :--- | :--- |
| **Arena Obsidian** | `#08080A` | Primary backdrop with subtle vertical gold beams & drifting dust motes |
| **Showdown Gold** | `#ECCB69` | Line-2 headlines, solid Scenario pills, outlined Dice pills, `CRIT` tiles, `-4°` Climax Stamp |
| **Crisp White** | `#FFFFFF` | Line-1 headlines, unit titles, modal headers |
| **Soft Silver** | `#CBD5E1` | Sub-spec lines & reality-check bullets |
| **HP Remaining** | `#6DC17E` | Active green segments on target's persistent HP bar |
| **HP Lost** | `#4A1414` | Depleted dark-crimson segments (`#EF4444` text readout at `0/XX HP`) |
| **Hit / Crit / Fracture Tiles** | `#38BDF8` / `#ECCB69` / `#F97316` | D10 outcome tiles (`-1 HIT`, `-3 CRIT`, `+3 FRAC`; `#171920` muted `MISS`) |

### 2. Thai Typography Scale (`@font-face` Chromium/HarfBuzz ONLY — ZERO Pillow `draw.text()`)
- **`Kanit ExtraBold` (`Kanit-ExtraBold.ttf`):** Massive `VS` (`190 px`), Modal `%` (`86 px`), `-4°` Climax Stamp (`56–64 px`), 2-line Question Headline (`48 px`), Scenario/Dice Pills (`27 px`), HP Readout (`35 px`).
- **`Kanit Bold` (`Kanit-Bold.ttf`):** Compact brand tag (`22 px`), bar/tile sublabels.
- **`Prompt SemiBold` (`Prompt-SemiBold.ttf`):** Sub-spec lines & reality-check bullets (**hard floor `26 px`**).

### 3. Persistent `1080×1920` Coordinate Map (Zero Layout Jumping Across Scenarios)
| Zone | Coordinates (`1080×1920`) | Purpose |
| :--- | :--- | :--- |
| **Compact Brand Bar** *(optional cue)* | `Y: 210–262 px` · `X: 60–885 px` | `GUNDAM MATH LAB` + slanted gold-bordered `EP XX` tag |
| **Persistent 2-Line Question Headline** | `Y: 290–422 px` · `X: 60–885 px` | Left-aligned borderless `White` + `Gold` question locked in place across `S02–S05` |
| **Scenario Pill Row + Spec Line** | `Y: 444–545 px` · `X: 60–885 px` | Left solid gold `SCENARIO` pill + Right outlined gold dice/cost pill + 1-line spec |
| **Persistent Segmented HP Bar** | `Y: 564–684 px` · `X: 60–885 px` | Target name + `VP` left, `XX/12 HP` right, `12` distinct rectangular segments |
| **Active Simulation / Chart Stage** | `Y: 706–1245 px` · `X: 60–885 px` | D10 outcome tiles, bar comparisons, modal verdict cards, `-4°` tilted climax stamp |
| **Bottom Miniature Cutout Stage** | `Y: 1320–1880 px` · `X: 0–1080 px` | Pure visual cutouts (`RX-78-2` left, generic ally silhouettes center, target right turning **dark greyscale** at `0 HP`!). **ZERO key text/numbers here.** |

### 4. Signature 5-Beat Visual Formula & Multi-Beat FFmpeg Rule
1. **`S01` Diagonal `VS` Intro (`0 ms` Frame-0 Hook):** Gold-obsidian top vs crimson-obsidian bottom separated by a diagonal `#ECCB69` line, massive center `VS`, transparent studio miniature cutouts, and face-up Tactics Card visual.
2. **`S02` Range / Combo Diagram:** Persistent arena header + expanding gold hex-ring highlighting generic allies (`เพื่อน 1`, `เพื่อน 2`) + bottom ally cutouts popping in as dice rise (`7 → 9 → 11`).
3. **`S03` Escalating Base Simulation:** Identical header & HP bar coordinates across `0 / 1 / 2` allies with illustrative D10 outcome tiles, live HP bar depletion, and gold-bordered Modal Verdict Card (`11.0%`).
4. **`S04` Boosters → Kill Cascade → `-4°` Climax Stamp:** FFmpeg `render_bar_strip_ffmpeg` bar wipes (`24.5% → 41.1% → 42.7%`) → `11d + Fracture (+3)` tile cascade dropping HP to `0/12` + defeated greyscale target cutout → semi-opaque dark scrim + full-width **`-4°` tilted gold stamp (`75.2% โอกาสยิงดับ!`)**.
5. **`S05` Verdict Hold & Reality Check:** Side-by-side KPI cards + concise gameplay constraint bullets + `-4°` tilted verdict stamp (`ทำได้จริง · แต่เกิดยาก!`) + CTA.
- **Clean Multi-Beat Compositing Rule:** Render each scenario beat as a short, clean standalone sub-MP4 and stitch with FFmpeg `concat` so old scenario pills, HP counts, and dice tiles **never ghost or bleed** under the next beat.
- **Cutout Rule (Preserve White Armor):** Extract official studio miniature cutouts with `scripts/extract_miniature_cutouts.py` using **4-connected border BFS flood-fill** (`remove_interior_holes=False` on white-armored units like `RX-78-2`, `True` only on non-white units like `Char's Zaku II`, `Epyon`, `Vidar`) + 1-pixel edge de-fringing.
