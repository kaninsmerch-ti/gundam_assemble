---
name: gundam-stat-showdown-analysis
description: >-
  Reusable Thai 9:16 Statistical Showdown Short production skill for Gundam
  Assemble (@tk.tabletop), modeled on Mathhammer Showdown (HZCWxaT2C1w):
  Obsidian #08080A + Gold #ECCB69 theatre HUD, Diagonal VS splash, persistent
  2-line question header, segmented HP bar depleting live, animated D10 outcome
  tiles, halo-free Bandai miniature cutouts (greyscale KO on 0 HP), -4 deg
  tilted gold climax stamp, and 5-act escalating storytelling (28-38s, $0 local
  HarfBuzz/Chromium + FFmpeg). Use whenever the user asks to ทำ analysis,
  วิเคราะห์สถิติ, จำลองโอกาส, เทียบดาเมจ, ยิงดับกี่ %, One-Shot probability,
  D10 damage comparison, Stat Showdown, or any statistical analysis / math
  breakdown Short or Reel.
---

# Gundam Assemble — Statistical Showdown Analysis Skill (`@tk.tabletop`)

Locks in the approved **Mathhammer-style Statistical Showdown format** (`EP 07 Rev 8` visual system) as the default blueprint whenever producing statistical analysis, kill-probability, or matchup-comparison Shorts (`1080×1920`, `30 fps`, **`28–38s`**).

For full quantified specs, easing tables, Latin-vs-Thai optical sizes, and Micro-SFX mix levels, read:
- [Statistical Showdown Playbook](../gundam-assemble-reel-production/references/statistical-showdown-playbook.md)
- [Overlay Safe Zones & Editorial Design](../gundam-assemble-reel-production/references/overlay-safe-zones-and-design.md) (§3F)
- [Social Reel QA Gatekeeper](../social-reel-qa/SKILL.md)
- [Thai Voiceover Director & Audio QA](../thai-voiceover-director-qa/SKILL.md)
- [Sound Effects — Phase 4 CC0 SFX Pass](../sound-effects/SKILL.md)
- [Full-Color Remotion Motion Reel](../gundam-remotion-motion-reel/SKILL.md)
- [Motion Design Principles](../motion-design/SKILL.md)

---

## When to Use & Hard Laws

Use this skill for any **data-backed analysis / matchup simulation / probability Short** (*"ยิงดับกี่ %?"*, *"คอมโบนี้คุ้มไหม?"*, *"เทียบอาวุธ A vs B"*, *"One-Shot simulation"*).

1. **Verified Math & Legal Rules Only:** Compute every `%` and damage distribution with `scripts/gundam_stats_engine.py` (`database/master_database.json`, deterministic `n = 100,000` D10 Monte Carlo: `4+` Hit = `70%`, `9–10` Crit = `20%`, `Zero System` `7+` Crit = `40%`, Crit die counts as Hit — **max 1 Tactics Card per activation**). Never guess numbers by hand.
2. **HarfBuzz/Chromium Thai Text ONLY:** Render all Thai overlays via **Edge-headless Chromium (`@font-face`)** or **FFmpeg `libass` (`HarfBuzz-ng`)** — **ZERO Pillow `draw.text()`** (`libraqm=False` breaks stacked Thai vowels/tone marks).
3. **No Jargon Overload in `28–38s` Shorts:** Keep raw metrics (`CV`, `ED/TL`, `SD`, scatter plots) for **`16:9` Long-Form (`6–10 min`)** videos. Translate Short VO to plain odds (*"โอกาสยิงดับ 11%"*, *"~1 ใน 10 ครั้ง"*).
4. **HITL Gate Discipline:** Follow [gundam-assemble-reel-production](../gundam-assemble-reel-production/SKILL.md) approval gates — pause for **Gate 2** (storyline + preview PNGs/QA strips) and **Gate 4** (draft MP4 + audio) before final export.
5. **Pronunciation & Evergreen Locks:** Always pronounce `Zaku` as **`"ซากุ"`**, **`RX-78-2`** as **`"อาร์เอ็กซ์ เจ็ดสิบแปด ขีด สอง"`**, use **`HP`** (never `"เลขความอึด"`), and say **`"ตอนหน้า"`** in closing CTAs (never hardcode episode numbers in spoken VO).

---

## End-to-End 5-Stage Analysis Workflow

### Stage 1 — Verify Math (`scripts/gundam_stats_engine.py`)
- Run or extend `python scripts/gundam_stats_engine.py` against `database/master_database.json` to verify all scenario probabilities (`0 / 1 / 2` conditions, upgrades, debuffs, `vs 1-Shield` robustness).
- Record exact closed-form check alongside `n = 100,000` Monte Carlo output in the episode guide (`<ep>-guide.md`) and YouTube pinned comment.
- Skip unrequested `B-TIER` stamps or `"แบบถูกกฎ"` disclaimers when the Short answers a pure `%` question.

### Stage 2 — Extract Halo-Free Cutouts (`scripts/extract_miniature_cutouts.py`)
- Source official white-background Bandai photos from `assets/miniature-references/`.
- Paint out Bandai corner watermarks first, then run **4-connected edge BFS flood-fill** + `1 px` edge de-fringing:
  - **White-armored units (e.g., `RX-78-2`):** `remove_interior_holes=False` (protects white armor panels).
  - **Non-white units (e.g., `Char's Zaku II`, `Epyon`, `Vidar`):** `remove_interior_holes=True` (clears enclosed leg/peg/wing gaps).
- Generate a **KO Defeated greyscale cutout** (`0%` saturation, `45%` brightness) for the target unit and cool-slate generic silhouettes for unnamed ally helpers.
- Inspect `qa_cutouts_dark.png` on `#08080A` via `read_file` (`MediaResolution: "high"`): confirm **zero eaten armor, zero white halos, zero copyright text**.

### Stage 3 — Build 5-Act Showdown Storyline & Persistent Layout
Follow [statistical-showdown-playbook.md](../gundam-assemble-reel-production/references/statistical-showdown-playbook.md#pillar-5--storytelling--pacing-structure-2838s-5-act-escalating-showdown-arc):
- **`S01` (`0:00–0:03.5`) — Diagonal `VS` Splash:** Gold-obsidian vs crimson-obsidian split, `-10°` glowing divider, massive `VS` (`180–200 px`), studio cutouts, key face-up Tactics Card visual — **instant Frame `0` (`0 ms` fade)**.
- **`S02` (`0:03.5–0:09`) — 1-Rule Combo Setup:** Persistent header + hex/range diagram highlighting only the single rule powering the math (no off-topic HP/VP lectures or named filler teammates).
- **`S03` (`0:09–0:18`) — Rule-of-Three Base Escalation:** 3 escalating beats (`fail → closer → breakthrough`) at **identical pixel coordinates** with live segmented HP bar, illustrative D10 outcome tiles, and Modal `%` verdict card.
- **`S04` (`0:18–0:28`) — Boosters → `0 HP` KO Climax:** Horizontal bar wipes (`render_bar_strip_ffmpeg`) → max-synergy tile cascade dropping HP to **`0/XX HP`** + greyscale defeated target cutout + dimming scrim (`rgba(5,5,8,0.68)`) + **full-width `-4°` tilted gold stamp** + `1-Shield` check.
- **`S05` (`0:28–0:36`) — Honest Reality Check + Request Loop:** Side-by-side KPI comparison + real-play constraint bullets + `-4°` verdict stamp (`ทำได้จริง · แต่เกิดยาก!`) + evergreen `"ตอนหน้าอยากดูคอมโบตัวไหน? เมนต์บอกเลย!"`.

Build Gate 2 HTML review via `build_storyline_review.py` and confirm `Unmentioned alerts: 0 | Role conflicts: 0`.

### Stage 4 — Render `$0` Local Multi-Beat Animations
Use `scripts/render_ep07_stat_animations.py` as the reference code blueprint:
- **Clean Multi-Beat Rule:** Render each scenario beat as a **standalone sub-MP4** and join with FFmpeg `concat` so old pills, HP values, and tiles **never ghost or bleed** under the next beat.
- **Fast Bars:** Use `render_bar_strip_ffmpeg` (pure FFmpeg `lavfi` + `geq`) for rounded solid progress bars — never tiny `< 100 px` Edge-headless windows.
- **Visual-Reset Cadence:** Trigger a visible change every **`1.5–2.5s`** (tile pop `80–120 ms`, bar wipe `600–900 ms`, card/modal pop `150–220 ms`, `-4°` stamp slam `120–160 ms`).
- **Audio & Micro-SFX Layer:** Pair tile pops (`Click`, `-16 dB`), crit/fracture (`Ping`, `-13 dB`), scenario swaps (`Whoosh`, `-16 dB`), and `0 HP` KO / `-4°` stamp (`Impact`, `-11 dB`) over Thai VO (`-14` to `-15 LUFS`) + ducked BGM (`-18` to `-22 dB`). Use [sound-effects](../sound-effects/SKILL.md) for bundled CC0 Micro-SFX picks, beat alignment, and loudness checks.
- **Optional Complex HUD/Chart Upgrade:** For complex animated HUD, hex-lane, dice-cascade, or morphing chart beats, build them in `remotion-studio/` using [gundam-remotion-motion-reel](../gundam-remotion-motion-reel/SKILL.md) (`spring()` + local Thai `FontFace`) and [motion-design](../motion-design/SKILL.md) principles instead of a separate Playwright `motion-broll` stack.
- **Zero-Cost Assets:** Export matching full-frame 9:16 preview PNGs (`assets/analytics-charts/`) and 4-frame progression QA sheets (`qa/*-anim-qa.jpg`).

### Stage 5 — Multimodal QA Gate (Mandatory Before Showing User)
1. **Arithmetic Parity Check:** Verify every illustrative D10 tile sequence sums **exactly** to the HP bar drop (`HP_after = max(0, HP_max - sum(tile_dmg))`).
2. **Visual Inspection (`MediaResolution: "high"`):** Open every full-frame preview PNG and 4-frame progression QA strip via `read_file` — check stacked Thai vowels/tone marks, zero overlap, zero right-rail/top-header intrusion, zero beat ghosting, and crisp cutout edges.
3. **Paired QA Audits:** Run [social-reel-qa](../social-reel-qa/SKILL.md) (plus `audit_reel_mp4.py --manifest` for Final Delivery) and [thai-voiceover-director-qa](../thai-voiceover-director-qa/SKILL.md) (`Showdown Mode` emotion arc).

---

## Quick-Reference Cheat Sheet (`1080×1920`)

| Spec | Standard Value |
| :--- | :--- |
| **Palette** | Obsidian `#08080A` · Gold `#ECCB69` · White `#FFFFFF` · Silver `#CBD5E1` · HP `#6DC17E` / `#4A1414` (`0 HP`: `#EF4444`) · Hit `#38BDF8` · Fracture `#F97316` |
| **Fonts (`assets/fonts/`)** | `Kanit ExtraBold`: `VS` `180–200 px`, Modal `%` `86–96 px`, `-4°` Stamp `56–68 px`, Headline `48–54 px`, Pills `27–30 px`, HP `31–35 px` · `Prompt SemiBold`: Spec/Bullets **`>= 26 px` floor** |
| **Safe Coordinates** | Interactive HUD/Text/HP/Tiles/Modal: **`X: 60–885 px`, `Y: 288–1260 px`** (optional compact brand bar `Y: 210–262 px`) · Pure-visual Bottom Cutouts: **`Y: 1320–1880 px`** (**ZERO text/numbers**) |
| **Runtime & Cadence** | **`28–38s`** total · visual change every **`1.5–2.5s`** · Frame-0 instant (`0 ms` fade) · pop `150–220 ms` · stamp `120–160 ms` |
| **Audio Mix** | VO `-14` to `-15 LUFS` · BGM `-18` to `-22 dB` · SFX `Click`/`Whoosh` `-16 dB`, `Ping` `-13 dB`, `KO Impact` `-11 dB` (`max_volume < -0.3 dB`) |
