---
name: social-reel-qa
description: >-
  Multimodal pre-publish Quality Assurance gatekeeper for 9:16 vertical short-form
  Reels, TikTok, and YouTube Shorts (adapted for Thai Gundam Assemble production).
  Combines catch-problems editorial triage, spoken-rhythm / AI-tell auditing,
  cross-platform safe-zone & Thai mobile typography verification, snappy 150-250ms
  motion checks, and automated FFmpeg MP4 audio/video inspection. Use before Gate 4
  approval (`timeline` mode), before Final Delivery (`final` mode), or whenever the
  user asks to QA, review, or audit a short-form Reel/TikTok/Shorts video.
---

# Social Reel QA Gatekeeper (`Catch-Problems Audit`)

Detection-only quality assurance gate modeled on `editorial-qa` severity triage (`BLOCKER` / `MAJOR` / `MINOR`) and spoken short-form audit patterns (`tt-humanizer` / `ig-humanizer`), extended with multimodal `1080×1920` visual, Thai typography, motion, and FFmpeg MP4 inspection.

> **Core Rule — Detection-Only Gate:** Never hand-wave with a rubber-stamp checklist. Inspect actual database facts, actual `capture` / extracted frames via `read_file`, and actual FFmpeg stream/loudness metrics. **Zero `BLOCKER` findings are allowed** before proceeding to **Gate 4** or **Final Delivery**.

---

## Execution Modes

1. **`script` Mode (Pre-Gate 2 — invokes paired `editorial-qa` checks):**
   - Inputs: `<ep>-storyline.json`, `database/master_database.json`, and `database/miniature_scale_reference.md`.
   - Verifies brief adherence, Thai peer-to-peer spoken rhythm (no corporate ad phrases like `ครบจบในกล่องเดียว` or `การันตี`), phonetic TTS spelling, zero unverified unit stats/card text, **Critical-Thinking Tier justification (5-axis anti-tier-inflation audit)** and **>= 1 Unique Deep-Analysis Beat** for Unit Review episodes, and clean Cast Audit (`0` unmentioned alerts / `0` role conflicts).
2. **`timeline` Mode (Pre-Gate 4 — before live invideo preview sign-off):**
   - Inputs: Live invideo timeline (`check_timeline` + `run_script` `bounds()` report) + `invideo_invideo:capture` contact sheet (`0.0s` + 1 mid-scene frame per scene, inspected via `read_file`).
   - Verifies structural cleanliness, Frame-0 visibility, cross-platform `1080×1920` safe zones, Thai typography sizes & line wrapping, `150–250 ms` overlay motion timing, and rigid-statue miniature cast accuracy.
3. **`final` Mode (Pre-Delivery — immediately after `export` MP4 download):**
   - Run the automated technical, Thai-shaper AST guard & 1:1 text-box auditor:
     ```powershell
     python .agents/skills/social-reel-qa/scripts/audit_reel_mp4.py --input "<path_to_final.mp4>" --manifest "<ep>-manifest.json" --sheet "<scratch_qa_sheet.jpg>" --textbox-sheet "<scratch_textbox_qa.png>"
     ```
   - Open **BOTH** `<scratch_qa_sheet.jpg>` AND **`<scratch_textbox_qa.png` (1:1 native `1080px`-wide zoomed Band 1 / Band 3 crops, `MediaResolution: "high"`)** with `read_file`. Confirm `thai_shaper_check.status == "PASS"`, verify EVERY stacked Thai vowel + tone mark (`ื+่`, `ิ+่`, `ั+้`, `้+ำ`, e.g. `เบื่อ`, `กลิ่น`, `ตั้ง`, `น้ำ`, `ซ้ำ`) inside every text box/pill renders completely and clears the box border, verify Frame 0 hook legibility, zero encoding artifacts, and clean exit status `0`.

---

## 6 Catch-Problems QA Pillars & Severity Rules

### Pillar 1 — Hook, Retention & Spoken Thai Rhythm
- **BLOCKER:** Frame `0.0s` is blank/faded dark or missing the SEO hook (`Game Name + Unit Name` or curiosity hook).
- **BLOCKER:** Any scene leaves stale overlay text on screen after its topic has ended, or total runtime fails pacing bounds (`< 20s` or `> 90s`).
- **MAJOR:** Robotic/corporate Thai phrasing (*"ครบจบในกล่องเดียว"*, *"ตอบโจทย์สายสะสม"*, *"การันตี"*), monotonous template repetition from the previous episode, or silent gaps `> 0.4s` between scenes.
- **MAJOR:** **Tier inflation** (assigning `S-TIER` / `A-TIER` without a 5-axis critical-thinking justification, or inflating every unit in a box to `S/A`), or a Unit Review script that only recites card stats/text without at least **1 concrete Unique Deep-Analysis Beat** (`25 VP` opportunity-cost math, D10/equal-TL odds, exact wording edge case, positioning risk, or cross-box/variant comparison).

### Pillar 2 — Factual Accuracy, Cast Focus & Rigid-Statue Pose-Lock
- **BLOCKER:** Any unit cost, VP, HP, Start TL, or Tactics card effect contradicts `database/master_database.json` or Bandai card imagery (including illegal 2-Tactics-Card combos in 1 activation).
- **BLOCKER:** **Showdown Arithmetic Parity failure** — in Statistical Showdown Mode, displayed D10 outcome tiles (`HIT`/`CRIT`/`FRAC`/`MISS`) do not sum to the exact HP drop shown on the segmented HP bar (`HP_after = max(0, HP_max - sum(tile_dmg))`), or displayed `%` probabilities do not match `scripts/gundam_stats_engine.py`.
- **BLOCKER:** Unmentioned/filler miniatures appear in a Solo Hero scene, wrong dice (`D20`/`D6` instead of `20 mm D10`) appear, miniature is sized like `125 mm` HG Gunpla, or any video clip exhibits joint bending / limb animation (violating `AGENTS.md`).

### Pillar 3 — Cross-Platform `9:16` Safe Zones (`1080×1920`)
- **BLOCKER:** *(Standard Reel Mode)* Any text, badge, card, or pill enters Top Danger (`Y < 290`), Bottom Danger (`Y > 1330`), Left Margin (`X < 80`), or Right Rail (`X > 880` — required clearance for YouTube Shorts/TikTok/IG buttons).
- **BLOCKER:** *(Statistical Showdown Mode)* Any interactive text, pill, HP bar, dice tile, modal card, or CTA leaves **`X: 60–885, Y: 288–1260`** (optional non-critical compact brand bar `Y: 210–262`), OR any key number/text is placed inside the **Bottom Cutout Stage (`Y: 1320–1880`)** (pure visual cutouts only!).
- **BLOCKER:** Any overlay covers the hero miniature's head or focal point in Band 2 (`Y: 470–1080`), or a showcased Tactics card overlaps Band 1 or Band 3 pill.

### Pillar 4 — Thai Typography & Mobile Readability (`33% Scale Test` + `1:1 Stacked-Mark Check`)
- **BLOCKER:** Missing, merged, floating, or border-clipped **stacked Thai vowels + tone marks** (`ื+่`, `ิ+่`, `ั+้`, `้+ำ`, e.g., `เบื่อ`, `กลิ่น`, `ตั้ง`, `น้ำ`, `ซ้ำ`) inside any Band 1 pill, text box, Band 3 caption, or cover — verify on **`*_textbox_qa.png` (1:1 native `1080px` crop, `MediaResolution: "high"`)**.
- **BLOCKER:** Using Pillow `draw.text()` for Thai overlays/pills on Windows (`libraqm=False`) — ALL Thai text boxes MUST be shaped by **FFmpeg `libass` (`HarfBuzz-ng`)** or **Edge-headless Chromium (`@font-face`)** only (enforced automatically by `audit_reel_mp4.py` `thai_shaper_check`).
- **BLOCKER:** Thai spelling or tone-mark rendering errors, raw Windows/Segoe color emojis baked into overlays, any body/spec text `< 28 px` (`< 26 px` hard floor in Statistical Showdown spec/bullet lines), or Band 3 copy wrapping to `>= 3` lines / overflowing pill bounds.
- **BLOCKER:** *(Statistical Showdown Cutouts)* Visible white background halos, eaten white armor (`RX-78-2`), interior white gaps between legs/wings, or leftover Bandai copyright watermarks on dark obsidian backgrounds.
- **MAJOR:** `Hook Title < 58 px` (`< 48 px` in Showdown 2-line header), `Hook Sub < 32 px`, or `Callout Copy < 36 px`; low contrast (white text directly over bright board without stroke/shadow or frosted plate); `text_subpixel` blur warnings on static text.

### Pillar 5 — Motion Pacing, SFX & Audio Mix
- **BLOCKER:** Audio stream missing, silent (`mean_volume < -28 dB`), or clipping (`max_volume >= -0.3 dB`).
- **BLOCKER:** *(Statistical Showdown Multi-Beat)* Ghosting or overlap between consecutive scenario beats (must render clean sub-MP4s stitched with FFmpeg `concat`).
- **MAJOR:** Entrance animations slower than `300 ms` (`> 9 frames`), static data screens held unchanged `> 2.5s` in Showdown Mode (violating visual-reset cadence), cheesy 360° spins / slow typewriter effects, BGM overpowering Thai VO (should duck at `-18` to `-22 dB` in Showdown Mode / `-16` to `-20 dB` standard), or mean loudness outside `-20` to `-10 dB` (`-14 LUFS` target).
- **MINOR:** Key beat transitions (dice tile pops, crit/fracture pings, card deck switches, KO `0 HP`, or `-4°` Verdict stamp) lack optional subtle `30–250 ms` micro-SFX (`Click` / `Ping` / `Whoosh` / `Impact`).

### Pillar 6 — Technical Delivery Spec (`audit_reel_mp4.py`)
- **BLOCKER:** File empty/missing, resolution != `1080×1920`, frame rate != `30 fps`, or missing stereo audio stream (`channels != 2`).

---

## Standard QA Scorecard Format (Required Output)

When reporting QA results internally or to the user, output this compact scorecard:

```markdown
### Social Reel QA Scorecard — <EP / Asset> (`<mode>` mode)
**Verdict:** PASS | PASS WITH POLISH | FAIL (Blockers: <N>)

| Pillar | Status | Notes |
| :--- | :---: | :--- |
| 1. Hook & Spoken Rhythm | PASS / WARN / FAIL | ... |
| 2. Facts, Cast & Pose-Lock | PASS / WARN / FAIL | ... |
| 3. 9:16 Safe Zones (`X:80–880`, `Y:290–465` / `1090–1330`) | PASS / WARN / FAIL | ... |
| 4. Thai Typography, 1:1 Stacked-Mark & 33% Readability | PASS / WARN / FAIL | ... |
| 5. Motion (`150–250 ms`) & Audio Mix | PASS / WARN / FAIL | ... |
| 6. Technical Delivery Spec | PASS / WARN / FAIL / N/A | ... |

**Findings:**
- `[SEVERITY]` (Location / Timestamp): Concrete evidence -> Exact fix.
```
