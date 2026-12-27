---
name: gundam-remotion-motion-reel
description: >-
  Reusable Thai 9:16 Full-Color Mecha Tactical Remotion Motion Reel workflow
  for Gundam Assemble (@tk.tabletop), locked from Pilot V3
  (PILOT-Remotion-Unicorn-V3.mp4): obsidian-navy #070B14-#0D1526 grid canvas,
  vivid full-color unit accents (Crimson #E11D48, Gold #F5B841, Cyan #38BDF8,
  Amber #F59E0B), strict "6 Beats = 6 Distinct Visual Types" variety rule
  (hero cutout, 3D box cover + VP chart, enemy skill lockdown UI, animated
  Hex lane + realistic D10 dice cascade + ally buff link, Timeline Track
  TL1-TL4, and authentic-scale 3-unit squad trio), 2-tier editorial Thai
  typography (Prompt SemiBold + Kanit ExtraBold), true Remotion spring()
  physics + TransitionSeries, $0 local render (~57s at --concurrency=8, 0
  Google Flow credits). Use whenever the user asks to create a Remotion motion
  reel, full-color motion graphic Short, unit dossier without Google Flow, or
  $0 animated Gundam Assemble Reel using remotion-studio/.
---

# Gundam Assemble — Full-Color Remotion Motion Reel Skill (`@tk.tabletop`)

Locks in the approved **Pilot V3 Remotion Full-Color Mecha Tactical format** (`1080×1920`, `30 fps`, **`~28–38s`**, **`0` Google Flow credits**, **`~57s` local render** via `remotion-studio/`).

For detailed scene archetypes, `<TransitionSeries>` zero-drift math, spring configs, and gotchas, read:
- [Scene Archetypes & Timing Reference](./references/scene-archetypes-and-timing.md)
- [Remotion Best Practices](../remotion-best-practices/SKILL.md)
- [Motion Design Skill](../motion-design/SKILL.md)
- [Social Reel QA Gatekeeper](../social-reel-qa/SKILL.md)
- [Thai Voiceover Director & Audio QA](../thai-voiceover-director-qa/SKILL.md)
- [Sound Effects — Phase 4 CC0 SFX Pass](../sound-effects/SKILL.md)

---

## When to Use & Hard Laws

Use this skill for **Full-Color Motion Graphic Shorts/Reels** (`Unit Dossier`, `Unit Spotlight`, `Box Breakdown`, `1-Ability Explainer`, or `Squad Overview`) when you want crisp After-Effects-grade `spring()` motion and live **Remotion Studio** timeline scrubbing **without** spending Google Flow video credits.

- **Format Lane Distinction:** Choose `gundam-remotion-motion-reel` for **Full-Color Motion Graphic Reels/Dossiers (`0` Flow credits)**, `gundam-assemble-reel-production` for **Google Flow / real tabletop footage Reels**, and `gundam-stat-showdown-analysis` for **Obsidian+Gold D10 Stat Showdown Shorts**.

1. **Full-Color Mecha Tactical Palette (NO B&W Monochrome):**
   - Base: Obsidian Navy `#070B14 → #0D1526` with subtle animated cyan tactical grid.
   - Accents driven by the featured unit/faction (default Unicorn palette: Crimson `#E11D48` + Gold `#F5B841` + Cyber Cyan `#38BDF8` + Amber `#F59E0B`). Let official painted miniature colors pop vibrantly.
2. **Mandatory "6 Beats = 6 Distinct Visual Types" Law:**
   - **NEVER** repeat the same single hero cutout across all beats. Alternate official Bandai box art, data comparison bars, enemy reaction UI, animated SVG Hex lanes, D10 dice cascades, Timeline tracks (`TL 1–4`), and multi-unit squad formations.
3. **2-Tier Editorial Thai Typography + HarfBuzz Law (`AGENTS.md` §4):**
   - Keep the signature 2-tier contrast (`Prompt SemiBold` top `44–46 px` + `Kanit ExtraBold` bottom `76–106 px`, tight tracking) inside `KineticHeader.tsx`.
   - Load local `assets/fonts/Kanit-ExtraBold.ttf`, `Kanit-Bold.ttf`, and `Prompt-SemiBold.ttf` via `FontFace` + `delayRender`/`continueRender` (`remotion-studio/src/fonts.ts`). **ZERO Pillow `draw.text()`**.
4. **Cross-Platform Safe Zones (`1080×1920`):**
   - Keep **ALL** readable Thai text, badges, charts, dice, and interactive UI strictly inside **`X: 70–880 px`, `Y: 300–1260 px`** (optional compact non-critical eyebrow at `Y: 218–266`).
   - Leave the bottom visual stage (`Y: 1320–1860 px`) pure visual flavor (miniature bases/glows only — **ZERO critical text or numbers**).
5. **Verified Bandai Data, Rigid Cutouts & Realistic Scale:**
   - Pull all stats, weapons, abilities, VP, HP, Start TL, and card text verbatim from `database/master_database.json`, `database/units.csv`, and `database/miniature_scale_reference.md`.
   - Extract cutouts with `scripts/extract_miniature_cutouts.py` (`remove_interior_holes=False` for white-armored units like `RX-78-2` / `Unicorn` / `Wing Zero`; `True` for non-white units like `Torohachi`, `Delta Plus`, `Char's Zaku II`).
   - Enforce realistic relative mm heights in squad formations (e.g., `Torohachi 38 mm << Delta Plus 53 mm < Unicorn 72 mm`).
   - **Never** bend, animate limbs, or re-pose miniature cutouts (`AGENTS.md` §1 Rigid Plastic Statue Lock).
6. **Windows PowerShell Law:**
   - Always invoke **`npm.cmd`** and **`npx.cmd`** (NEVER bare `npm` / `npx`, which fail under Windows PowerShell execution policies).
7. **Evergreen CTAs & HITL Discipline:**
   - Always say **`"ตอนหน้า"`** in spoken VO and CTA headlines (never hardcode episode numbers).
   - Keep [gundam-assemble-reel-production](../gundam-assemble-reel-production/SKILL.md) HITL gates before finalizing public episodes.

---

## End-to-End 5-Stage Production Workflow

### Stage 1 — Prepare Halo-Free Cutouts & Box Artwork
- Extract official white-background Bandai photos from `assets/miniature-references/<SET>/` using `scripts/prepare_ex01_remotion_assets.py` (reference template):
  - White armor (`Unicorn`, `RX-78-2`, `Aerial`): `remove_interior_holes=False`.
  - Non-white armor (`Torohachi`, `Delta Plus`, `Char's Zaku II`): `remove_interior_holes=True`.
  - Crop official box cover white letterbox bars cleanly (`min_c < 245` row/col bounds).
- Visually inspect the dark-navy QA sheet (`qa_*_dark.png`) via `read_file` (`MediaResolution: "high"`) — verify zero white halos, zero eaten armor, and zero copyright watermarks.

### Stage 2 — Write Storyline, Synthesize Thai VO & Build Synced Audio + Timings JSON
- Draft 6 tight scenes (`B01`–`B06`, target **`28–38s`**) matching the 6 distinct visual types in [scene-archetypes-and-timing.md](./references/scene-archetypes-and-timing.md).
- Synthesize Thai VO via `scripts/prepare_episode_tts.py` (**PaxaLabs `paxa-tts-flash-v2`, voice `kluaytod`** primary; Gemini `Fenrir` / local `edge-tts` fallbacks). Re-trim with `--trim-only --tempo 1.12–1.16` if needed (`0` extra TTS credits).
- Run `scripts/prepare_remotion_v3_public.py` (adapted for the episode) to:
  1. Copy fonts (`Kanit-ExtraBold.ttf`, `Kanit-Bold.ttf`, `Prompt-SemiBold.ttf`) and verified PNG cutouts into `remotion-studio/public/`.
  2. Mix cached trimmed VO + ducked lo-fi BGM (`-21 dB`, `volume=0.09`) + Micro-SFX (`Impact` / `Whoosh` / `Pop` aligned to transitions & mid-beat pauses) into a single stereo `48 kHz` WAV (`public/audio/<ep>-audio.wav`). Use [sound-effects](../sound-effects/SKILL.md) for the `109` bundled CC0 `.ogg` files under `.agents/skills/sound-effects/sfx/` (`kit/`, `impact/`, `whoosh/`, `pop/`, `riser/`, `glitch/`, `ding/`, `click/`, read directly by FFmpeg) instead of relying only on the 3 legacy `ep02` WAV files.
  3. Emit `src/<ep>Timings.json` containing exact `fps: 30`, `transFrames: 12`, `totalFrames`, `beatStartFrames`, `beatDurFrames`, and `cueFrames`.

### Stage 3 — Author 6 Distinct Remotion Scenes (`remotion-studio/src/`)
Follow [remotion-best-practices](../remotion-best-practices/SKILL.md) and [motion-design](../motion-design/SKILL.md):
- Drive **100%** of motion via `useCurrentFrame()`, `spring()`, `interpolate()`, and `<TransitionSeries>` — **NO raw CSS transitions/animations**.
- Use the **zero-audio-drift `<TransitionSeries>` formula** (with `TRANS = 12` frames):
  - `Seq[0..4]`: `durationInFrames = beatDurFrames[i] + TRANS`
  - `Seq[5]`: `durationInFrames = beatDurFrames[5]`
  - Every scene aligns identically to the mixed WAV audio track (`sum(seqDur) - 5*TRANS == totalFrames`).
- Reuse `src/fonts.ts`, `src/components/TacticalBackdrop.tsx`, and `src/components/KineticHeader.tsx`.
- Register the new `<Composition id="<EpId>" ... width={1080} height={1920} fps={30} />` in `src/Root.tsx`.

### Stage 4 — Type-Check, Preview in Studio (Optional) & Render (`~57s`)
From `remotion-studio/`:
```powershell
npx.cmd tsc --noEmit
# Optional live preview & timeline scrubbing in browser:
npm.cmd run studio
# Final $0 local MP4 export (--concurrency=8):
npx.cmd remotion render <EpId> "../canva/Gundam Assemble/<EP>/<EP>-Remotion-FINAL.mp4" --concurrency=8 --crf=17
```
*(If headless shell ever fails, pass `--browser-executable="C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"`.)*

### Stage 5 — Automated & Multimodal Visual QA (Mandatory)
1. Run `audit_reel_mp4.py`:
   ```powershell
   python .agents/skills/social-reel-qa/scripts/audit_reel_mp4.py --input "canva/Gundam Assemble/<EP>/<EP>-Remotion-FINAL.mp4" --sheet "canva/Gundam Assemble/<EP>/qa/<ep>_contact_sheet.jpg"
   ```
   Verify **`0` `BLOCKER`s**: `1080×1920`, `30.0 fps`, stereo `48 kHz`, `max_volume < -0.3 dB`, `mean_volume` in `[-20, -10] dB`, `thai_shaper_check == PASS`.
2. Extract and inspect via `read_file` (`MediaResolution: "high"`):
   - **6-beat mid-point sheet (`3×2`)** — confirm vibrant full color, **6 distinct visual types**, zero overlap between text/UI and cutouts, and authentic relative miniature scale.
   - **1:1 native-width `1080px` Thai text-box crop sheet** — verify every stacked Thai vowel + tone mark (`ไม่ได้`, `ที่`, `สี่`, `เพื่อน`, `เริ่ม`, `ที่สุด`, `กล่อง`, `เมนต์`) is crisp and unclipped.
   - **Frame `0.00s` proof** — instant scroll-stopping hook (`opacity: 1`, `0 ms` fade-in).
3. Fix any defect, re-render, and re-verify before delivering.

---

## Quick-Reference Specs & Live Blueprints

| Spec | Standard Value |
| :--- | :--- |
| **Project Folder** | `remotion-studio/` (`PilotUnicornV3.tsx` + `src/scenes/Scene1–6`) |
| **Canvas / Codec** | `1080×1920`, `30 fps`, H.264 (`--crf=17`, `--concurrency=8`, `yuv420p`) |
| **Palette** | Navy `#070B14→#0D1526` · Crimson `#E11D48` · Gold `#F5B841` · Cyan `#38BDF8` · Amber `#F59E0B` |
| **Fonts (`public/fonts/`)** | `Kanit ExtraBold` (`76–106 px` headlines) · `Kanit Bold` (`22–28 px` badges) · `Prompt SemiBold` (`>= 24–26 px` body, `44–46 px` top tier) |
| **Safe Band** | Text/UI/Charts/Dice: **`X: 70–880 px`, `Y: 300–1260 px`** · Bottom visuals only: `Y: 1320–1860 px` |
| **Audio Mix** | VO `-15 LUFS` · BGM `volume=0.09` (`-21 dB`) · SFX `Impact`/`Whoosh`/`Pop` (`0.14–0.26`) · Master `max < -0.3 dB` |
| **Cost & Speed** | **`0` Google Flow credits** · `$0` local render · **`~57s`** per `~34s` Reel |

**Live Reference Implementation:**
- Entry & Timeline: [PilotUnicornV3.tsx](file:///c:/Time/Project/Gundam%20Assemble/remotion-studio/src/PilotUnicornV3.tsx)
- Components: [KineticHeader.tsx](file:///c:/Time/Project/Gundam%20Assemble/remotion-studio/src/components/KineticHeader.tsx) · [TacticalBackdrop.tsx](file:///c:/Time/Project/Gundam%20Assemble/remotion-studio/src/components/TacticalBackdrop.tsx) · [fonts.ts](file:///c:/Time/Project/Gundam%20Assemble/remotion-studio/src/fonts.ts)
- Prep Helpers: [prepare_ex01_remotion_assets.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/prepare_ex01_remotion_assets.py) · [prepare_remotion_v3_public.py](file:///c:/Time/Project/Gundam%20Assemble/scripts/prepare_remotion_v3_public.py)
