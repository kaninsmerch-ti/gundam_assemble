# Scene Archetypes, Sync Math & Gotchas (`gundam-remotion-motion-reel`)

Proven blueprint extracted from **`PILOT-Remotion-Unicorn-V3.mp4`** (`1080×1920`, `30 fps`, `33.77s`, `1,013` frames, `57s` render at `--concurrency=8`).

---

## 1. The 6 Proven Full-Color Visual Archetypes (Zero Repetition)

| Beat | Component (`remotion-studio/src/scenes/`) | Visual Type | Transition In (`12 f`) | Motion Craft (`spring()` / `interpolate()`) |
| :-: | :--- | :--- | :--- | :--- |
| **`B01`** | `Scene1Hook.tsx` | **Hero Full-Color Cutout + Orbital Ring** | *Instant Frame 0* (`0 ms` fade) | Slow camera push (`1.00 → 1.055`), rotating dashed ring (`frame * 0.48`), pulsing halo, badge pop (`damping: 16, stiffness: 200`) |
| **`B02`** | `Scene2BoxVP.tsx` | **Official 3D Box Cover Card + Staggered VP Comparison Bars** | `slide({direction: 'from-bottom'})` | `perspective: 1100` card tilt (`-16° → -4°`), staggered horizontal VP bars (`i * 6 f`, hero highlighted crimson→gold) |
| **`B03`** | `Scene3ResponseLock.tsx` | **Enemy Cutout (`Char's Zaku II`) + Skill Lockdown UI** | `slide({direction: 'from-right'})` | On `cueFrames.b03_badge`: crimson strike bars sweep `scaleX(0→1)`, `-6°` `✕ RESPONSE LOCKED` stamp slams (`damping: 14, stiffness: 250`), panel shakes `10 px` decay, enemy dims/desaturates (`saturate: 1→0.25`) |
| **`B04`** | `Scene4BeamMagnum.tsx` | **SVG `4-Hex` Range Lane + `8× D10` Dice Cascade + Ally Buff Card** | `wipe({direction: 'from-left'})` | Beam draws *behind* hex labels, 8 realistic D10 tiles pop staggered `3 f` apart (`CRIT 9–10` gold, `HIT 4–8` cyan, `MISS 1–3` muted slate), `Rng 3` ally buff card slides up on `cueFrames.b04_spec` |
| **`B05`** | `Scene5TimelineCaveat.tsx` | **Animated `TL 1–4` Timeline Track** | `slide({direction: 'from-bottom'})` | Each squad cutout glides along its track lane into its exact `Start TL` slot (`i * 10 f` stagger) — visually proves why heavy `10 VP / TL 3` units act later |
| **`B06`** | `Scene6SquadClimax.tsx` | **Authentic-Scale `3-Unit` Box Squad Trio + Masked CTA Swap** | `slide({direction: 'from-right'})` | Staggered trio rise respecting mm scale (`38 mm` left << `53 mm` right < `72 mm` center hero), scrolling background watermark, `overflow: hidden` vertical mask swap on `cueFrames.b06_swap` (zero ghosting!) |

---

## 2. Exact Zero-Audio-Drift `<TransitionSeries>` Math

In Remotion, `<TransitionSeries>` overlaps consecutive sequences by `TRANS` frames (`12 f = 0.40s` at `30 fps`):

```text
totalFrames = sum(sequenceDurations) - (numTransitions * TRANS)
```

To lock every scene's visual beat squarely to the pre-mixed stereo WAV (`public/audio/<ep>-audio.wav`):

```tsx
const TRANS = timings.transFrames; // 12
const transTiming = springTiming({config: {damping: 200}, durationInFrames: TRANS});

// Scenes 0..4 get +TRANS so each transition finishes cleanly on beatStartFrames[i+1]
<TransitionSeries.Sequence durationInFrames={d[0] + TRANS}><Scene1Hook /></TransitionSeries.Sequence>
<TransitionSeries.Transition presentation={slide({direction: 'from-bottom'})} timing={transTiming} />
// ...
// Final scene (index 5) gets EXACT d[5] (no trailing transition)
<TransitionSeries.Sequence durationInFrames={d[5]}><Scene6SquadClimax swapFrame={c.b06_swap} /></TransitionSeries.Sequence>
```

Check invariant: `sum(d[0..4] + TRANS) + d[5] - 5 * TRANS === sum(d[0..5]) === totalFrames`. **Zero audio drift.**

---

## 3. Production Gotchas (Solved in Pilot V3 — Do Not Regress)

1. **PowerShell blocks `.ps1`:** Always run `npm.cmd` and `npx.cmd` instead of bare `npm` / `npx`.
2. **Multiline `KineticHeader` headlines:** Keep `whiteSpace: 'pre-line'` inside `KineticHeader.tsx` so `{'ศัตรูกด Response\nไม่ได้เลย'}` breaks cleanly onto 2 lines instead of collapsing into 1 long line.
3. **SVG Beam Over Text:** In hex range diagrams (`Scene4BeamMagnum.tsx`), always render in strict paint order: **hex polygons → translucent beam line → `<text>` labels** so laser glows never cut across `RX-0` / `RNG 4` labels.
4. **Realistic D10 Odds:** Show realistic D10 tile mixes matching official rules (`4+` Hit = `70%`, `9–10` Crit = `20%`, `1–3` Miss = `30%` — e.g., `7, 9, 3, 10, 6, 2, 4, 9`) instead of fake all-hit rows.
5. **Safe-Zone Squad Summary Bar:** In `Scene6SquadClimax.tsx`, keep the `22 VP` squad summary bar above the cutouts (`top: 636px`, inside `Y: 300–1260`) — never down at `Y: 1585` where TikTok/Reels native captions overlap it.
6. **White-Armor Cutout Protection:** Always set `remove_interior_holes=False` on white units (`Unicorn`, `RX-78-2`, `Wing Zero`, `Aerial`) when calling `extract_miniature_cutouts.remove_white_bg_bfs()` so interior white armor stays 100% solid.
7. **Reuse `remotion-studio/` Across Episodes:** Create a new composition file (e.g., `src/Ep09Torohachi.tsx`) and register a new `<Composition id="Ep09Torohachi" ... />` in `src/Root.tsx` rather than duplicating `node_modules/`.
8. **Optional Alternative (No React):** For quick single-shape UI B-roll inserts, see [motion-broll](../../motion-broll/SKILL.md).

---

## 4. Standard Commands

```powershell
# 1. Prep cutouts & cropped box cover (adapt script per set, e.g., EX02 / PA01)
python scripts/prepare_ex01_remotion_assets.py

# 2. Synthesize PaxaLabs Thai VO (primary engine, kluaytod voice)
python scripts/prepare_episode_tts.py --storyline "canva/Gundam Assemble/<EP>/<ep>-storyline.json" --out-dir "assets/audio/<ep>_paxa_scenes" --prefix "<ep>" --engine auto --tempo 1.14

# 3. Copy fonts/images, mix VO + BGM + Micro-SFX, and emit src/<ep>Timings.json
python scripts/prepare_remotion_v3_public.py

# 4. Type-check, preview in browser, and render final MP4 (~57s @ --concurrency=8)
Set-Location "remotion-studio"
npx.cmd tsc --noEmit
npm.cmd run studio
npx.cmd remotion render <EpId> "../canva/Gundam Assemble/<EP>/<EP>-Remotion-FINAL.mp4" --concurrency=8 --crf=17

# 5. Automated MP4 + Thai Shaper QA
python .agents/skills/social-reel-qa/scripts/audit_reel_mp4.py --input "canva/Gundam Assemble/<EP>/<EP>-Remotion-FINAL.mp4" --sheet "canva/Gundam Assemble/<EP>/qa/<ep>_contact_sheet.jpg"
```
