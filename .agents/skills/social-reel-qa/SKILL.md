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
   - Verifies brief adherence, Thai peer-to-peer spoken rhythm (no corporate ad phrases like `ครบจบในกล่องเดียว` or `การันตี`), phonetic TTS spelling, zero unverified unit stats/card text, and clean Cast Audit (`0` unmentioned alerts / `0` role conflicts).
2. **`timeline` Mode (Pre-Gate 4 — before live invideo preview sign-off):**
   - Inputs: Live invideo timeline (`check_timeline` + `run_script` `bounds()` report) + `invideo_invideo:capture` contact sheet (`0.0s` + 1 mid-scene frame per scene, inspected via `read_file`).
   - Verifies structural cleanliness, Frame-0 visibility, cross-platform `1080×1920` safe zones, Thai typography sizes & line wrapping, `150–250 ms` overlay motion timing, and rigid-statue miniature cast accuracy.
3. **`final` Mode (Pre-Delivery — immediately after `export` MP4 download):**
   - Run the automated technical & frame-extraction audit script:
     ```powershell
     python .agents/skills/social-reel-qa/scripts/audit_reel_mp4.py --input "<path_to_final.mp4>" --sheet "<scratch_qa_sheet.jpg>"
     ```
   - Open `<scratch_qa_sheet.jpg>` with `read_file` and verify visual crispness, Frame 0 hook legibility, zero rendering/encoding artifacts, and clean exit status `0`.

---

## 6 Catch-Problems QA Pillars & Severity Rules

### Pillar 1 — Hook, Retention & Spoken Thai Rhythm
- **BLOCKER:** Frame `0.0s` is blank/faded dark or missing the SEO hook (`Game Name + Unit Name` or curiosity hook).
- **BLOCKER:** Any scene leaves stale overlay text on screen after its topic has ended, or total runtime fails pacing bounds (`< 20s` or `> 90s`).
- **MAJOR:** Robotic/corporate Thai phrasing (*"ครบจบในกล่องเดียว"*, *"ตอบโจทย์สายสะสม"*, *"การันตี"*), monotonous template repetition from the previous episode, or silent gaps `> 0.4s` between scenes.

### Pillar 2 — Factual Accuracy, Cast Focus & Rigid-Statue Pose-Lock
- **BLOCKER:** Any unit cost, VP, HP, Start TL, or Tactics card effect contradicts `database/master_database.json` or Bandai card imagery.
- **BLOCKER:** Unmentioned/filler miniatures appear in a Solo Hero scene, wrong dice (`D20`/`D6` instead of `20 mm D10`) appear, miniature is sized like `125 mm` HG Gunpla, or any video clip exhibits joint bending / limb animation (violating `AGENTS.md`).

### Pillar 3 — Cross-Platform `9:16` Safe Zones (`1080×1920`)
- **BLOCKER:** Any text, badge, card, or pill enters Top Danger (`Y < 290`), Bottom Danger (`Y > 1330`), Left Margin (`X < 80`), or Right Rail (`X > 880` — required clearance for YouTube Shorts/TikTok/IG buttons).
- **BLOCKER:** Any overlay covers the hero miniature's head or focal point in Band 2 (`Y: 470–1080`), or a showcased Tactics card overlaps Band 1 or Band 3 pill.

### Pillar 4 — Thai Typography & Mobile Readability (`33% Scale Test`)
- **BLOCKER:** Thai spelling or tone-mark rendering errors, raw Windows/Segoe color emojis baked into overlays, any text `< 28 px` on `1080×1920`, or Band 3 copy wrapping to `>= 3` lines / overflowing pill bounds.
- **MAJOR:** `Hook Title < 58 px`, `Hook Sub < 32 px`, or `Callout Copy < 36 px`; low contrast (white text directly over bright board without stroke/shadow or frosted plate); `text_subpixel` blur warnings on static text.

### Pillar 5 — Motion Pacing, SFX & Audio Mix
- **BLOCKER:** Audio stream missing, silent (`mean_volume < -28 dB`), or clipping (`max_volume >= -0.3 dB`).
- **MAJOR:** Entrance animations slower than `300 ms` (`> 9 frames`), cheesy 360° spins / slow typewriter effects, BGM overpowering Thai VO (should duck at `-16` to `-20 dB`), or mean loudness outside `-20` to `-10 dB` (`-14 LUFS` target).
- **MINOR:** Key beat transitions (e.g., card deck switches or `S-TIER` Verdict stamp) lack optional subtle `50–150 ms` micro-SFX (`Whoosh` / `Pop` / `Impact`) or climax emphasis `Pop`.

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
| 4. Thai Typography & 33% Mobile Readability | PASS / WARN / FAIL | ... |
| 5. Motion (`150–250 ms`) & Audio Mix | PASS / WARN / FAIL | ... |
| 6. Technical Delivery Spec | PASS / WARN / FAIL / N/A | ... |

**Findings:**
- `[SEVERITY]` (Location / Timestamp): Concrete evidence -> Exact fix.
```
