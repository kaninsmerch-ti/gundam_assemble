# *Gundam Assemble* Physical Scale & Proportion Reference

Evidence-backed physical dimensions, Bandai hybrid scale architecture, and prompt-ready proportion cues for every *Gundam Assemble* miniature, accessory, and tabletop prop.
Always consult this file (or `scale_specs` in [`master_database.json`](./master_database.json)) before writing any **Google Flow** or `image-generator` prompt so every miniature appears at authentic real-world tabletop size—never 1/144 HG Gunpla size or uniform 50mm guesses.

---

## 1. Verified Physical Tabletop System Benchmarks

| Component / Prop | Exact Dimensions | Visual Proportion Cue (vs. Benchmark `PA01-U01` RX-78-2 @ `56 mm`) |
| :--- | :--- | :--- |
| **1-Hex Black Plastic Base** | **`48 mm`** point-to-point × **`42 mm`** flat-to-flat × **`4 mm`** thick (`3 mm` peg holes) | Often rounded to "~50 mm hex base"; older starter round bases are `47.5–48 mm` × `5 mm`. |
| **Game Map (`GM01` / `GM02`)** | **`740 × 660 mm`** (`13 × 12` hexes; rubber-backed mat) | Each printed map hex is `~54–55 mm` point-to-point (`~47–48 mm` flat-to-flat), leaving a crisp `~3–4 mm` border around each `48×42 mm` mini base. |
| **Timeline Mat (`TL01` / `TL02`)** | **`200 × 740 mm`** | Runs cleanly beside the `740 mm` long edge of `GM01`/`GM02`. |
| **Unit Card** | **`100 × 148 mm`** (Japanese *Hagaki* postcard size) | **`~2.6–3.0×` taller** than a standing `50–56 mm` MS figure! |
| **Tactics Card** | **`63 × 88 mm`** (Standard TCG card size) | **`~1.6–1.7×` taller** than a standing `50–56 mm` MS figure! |
| **Glossy D10 Die** | **`~18–22 mm`** tall (standard `20 mm`) | **`~1/3` to `2/5`** of a standing MS height, and **`~40%`** of one hex base width. |
| **`TE01` Rocky Area Terrain** | **`~35–40 mm`** per elevation tier; top socket = `48 × 42 mm` hex | One rock riser tier lifts a mini roughly `~0.6–0.7×` a standing MS height. |
| **Mr. Hobby Acrysion 10ml Paint Jar (`PA01`)** | **`33 mm Ø × 44 mm H`** | Cross-checked in `PA01-group-painted-and-paints.jpg`: `PA01-U01` RX-78-2 (`56 mm`) stands only `~12 mm` taller than the jar! |
| **Adult Human Hand (Scale Anchor)** | Index fingertip **`~16–18 mm`** wide | Fingertip width is **`~1/3`** of a hex base; thumb & index pinch lifts a `~50–65 mm` mini easily by its hex base (NOT palm-sized `125–130 mm` 1/144 HG Gunpla). |

---

## 2. Bandai Hybrid Scale Architecture

- **Standard Mobile Suits (`~1/350–1/360` scale):** Canonical `18.0 m` MS (RX-78-2, Aerial, Zaku II) measure `~50–52 mm` figure height (excluding the `4 mm` hex base, so `~54–56 mm` grounded total). Shorter Wing MS (`16.2–16.7 m`: Leo, Heavyarms) sit around `~45–48 mm` figure height; taller late-UC / heavy suits (`21.7–25.6 m`: Unicorn Destroy Mode, Nu Gundam, Sazabi, Zeong) scale up noticeably to `~60–72 mm` body height.
- **Flight Pegs & Vertical Weapons/Wings:** Vertical flight pegs (`+15–25 mm`) and towering vertical weapons/wings (`Epyon` Beam Sword, `Zeta` Hyper Mega Launcher, `Pharact` Beam Arquebus, `Vidar` high peg, `Barbatos` Tail Blade) stretch total tabletop silhouette height up to **`75–115 mm`** on a single `48×42 mm` base.
- **Upscaled Petite MS (`~1/180–1/200`):** `EX01-U02 Torohachi` (canon `~3.8 m`) is upscaled to a `~20 mm` cockpit pod (`~38 mm` total on peg) for tabletop visibility and paintability.
- **Twin-Pod Shared 1-Hex Bases:** `DX01-U05 Ball`, `EX09 Ball`, `DX01-U11 Oggo`, and `EX03 Magella Top` mount **2 micro-units on one shared `48×42 mm` hex base**.
- **Compressed Fleet Scale (`~1/2400–1/3000`):** Battleships compress `234–345 m` hulls onto joined multi-hex bases: `DX01-U12 Musai` (`2-hex`, `~95–105 mm` long), `DX01-U06 White Base` (`3-hex`, `~105–115 mm` long), `DX02 Archangel` (`3-hex`, `~115–125 mm` long).
- **Multi-Hex Giant MS / Bosses:** `EX08 Sazabi` (`2-hex`, `~88 mm` base × `~87 mm` tall), `DX03 Dark Gundam Mobile` (`2-hex`, `~105 mm` tall), and `DX03 Dark Gundam Boss` (`multi-hex cluster`, `~133 mm` tall × `~116 mm` wide).

---

## 3. Scale Tier Quick-Reference (`XS` – `MULTI-HEX`)

| Tier | Total Tabletop Height | vs. `PA01-U01` RX-78-2 (`56 mm`) | vs. `20 mm` D10 Die | Typical Units |
| :---: | :---: | :---: | :---: | :--- |
| **`XS`** | `28–42 mm` | `~0.55–0.75×` | `~1.5–2.1×` | Prone `PA01 Guncannon` (`32 mm`), `Magella Top` (`33 mm`), `Magella Attack` (`37 mm`), `Torohachi` (`38 mm`), `Skygrasper` (`42 mm`) |
| **`S`** | `43–54 mm` | `~0.80–0.96×` | `~2.2–2.7×` | `Leo` (`51–53 mm`), `Heavyarms` (`54 mm`), `Delta Plus` (`53 mm`), `Strike LG` (`54 mm`), `DX01 Ball` (`49 mm`), `Maxter` (`53 mm`) |
| **`M`** | `55–66 mm` | `~0.98–1.18×` | `~2.8–3.3×` | `PA01 RX-78-2` (`56 mm`), `Gouf` (`55 mm`), `Char's Zaku II` (`65 mm`), `Aerial` (`64 mm`), `Darilbalde` (`65 mm`), `Tallgeese` (`65 mm`) |
| **`L`** | `67–88 mm` | `~1.20–1.57×` | `~3.4–4.4×` | `Wing Zero EW` (`67 mm`, `77 mm` wide!), `ST01 RX-78-2` (`69 mm`), `Unicorn` (`72 mm`), `Barbatos` (`79 mm`), `Pharact` (`88 mm`), `Zeong` (`88 mm`), `Nu Gundam` (`88 mm`) |
| **`XL`** | `89–115 mm` | `~1.59–2.05×` | `~4.5–5.8×` | `Gundam Vidar` (`93 mm`), `Burning/God Gundam` (`103 mm`), `Gundam Epyon EW` (`111 mm`), `Zeta Gundam` (`115 mm`) |
| **`MULTI-HEX`** | `51–133 mm` (`2–4+` hexes) | `2–3×` wider base footprint | `2–4×` hexes wide | `Sazabi` (`2-hex`), `Musai` (`2-hex`), `White Base` (`3-hex`), `Archangel` (`3-hex`), `Dark Gundam Boss` (`multi-hex`) |

---

## 4. Ready-to-Use Multi-Unit Scale Comparison Cheatsheet (For Reels)

- **`ST01` Starter Set Height Ranking (Shortest → Tallest):** `Char's Zaku II` (`65 mm`) < `Wing Zero EW` (`67 mm` tall, widest at `77 mm`) < `RX-78-2` (`69 mm`) < `Barbatos Lupus Rex` (`79 mm` at tail tip, `50 mm` at head) < `Gundam Vidar` (`93 mm` on tall flight peg) < `Gundam Epyon EW` (`111 mm` with vertical green Beam Sword — **~1.7× taller than Char's Zaku II!**).
- **EP 02 Trio (`Char's Zaku II + Vidar + RX-78-2`):** `Vidar` (`93 mm`) sits noticeably highest on its long flight peg (`~1.43×` taller than `Char's Zaku II`), while `RX-78-2` (`69 mm`) and `Char's Zaku II` (`65 mm`) are nearly equal height—all three on identical `48×42 mm` 1-hex bases.
- **`Char's Zaku II` (`65 mm`) vs. `Wing Zero EW` (`67 mm`):** Nearly identical total height on flight pegs, but `Wing Zero EW` has a much wider horizontal silhouette (`77 mm` wingspan vs. `49 mm` width).
- **`EX01 Unicorn Destroy Mode` (`72 mm`) vs. `Torohachi` (`38 mm`):** Unicorn towers **~1.9× taller** overall (and >3× larger in body volume) while both sit on `48×42 mm` bases.
- **`EX08 Nu Gundam` (`88 mm`, 1-hex) vs. `Sazabi` (`87 mm`, 2-hex):** Nearly equal vertical height due to Nu's tall Fin Funnel wing, but Sazabi is **~2× wider** across its joined 2-hex base (`~88 mm` base × `~96 mm` wide).
- **`PA01 RX-78-2` (`56 mm`) vs. `Guncannon` (`32 mm`) vs. `Guntank` (`65 mm`):** Prone `Guncannon` is barely half the height of `RX-78-2`; `Guntank`'s head is lower (`~42 mm`), but its angled shoulder cannons reach `~65 mm`.

---

## 5. Complete Unit Scale Catalog (All 63 Database Units + 15 Preview-Set Units)

> **Measurement Method Tags:** `photogrammetry_individual` = measured directly from isolated Bandai `1500×1500` studio photo calibrated to its `47 mm` 3/4 hex base width (±3–5 mm perspective tolerance); `photogrammetry_lineup` = measured from Bandai painted group-lineup image calibrated to each unit's own hex base; `estimated_from_lore_and_preview` = derived from canon size + preview visual.

| Unit ID | Set | Unit Name | Canon (m) | Base Footprint | Mount Type | Total H (mm) | Max W (mm) | Tier | Method | Prompt Scale Cue |
| :--- | :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| `ST01-U01` | `ST01` | **Gundam** | 18.0 | `48x42` | `short_riser_peg` | `69` | `67` | **`M`** | `photogrammetry_individual` | ~69mm tall (~52mm body on short riser peg) x ~67mm wide with horizontal Beam Saber, ~1.4x hex base height, ~3.4x a 20mm D10 die |
| `ST01-U02` | `ST01` | **Wing Gundam Zero (EW)** | 16.7 | `48x42` | `vertical_flight_peg` | `67` | `77` | **`L`** | `photogrammetry_individual` | ~67mm tall on vertical flight peg x ~77mm wide wingspan (wings extend wider than its 48x42mm hex base), ~3.3x a 20mm D10 die |
| `ST01-U03` | `ST01` | **Gundam Barbatos Lupus Rex** | 19.0 | `48x42` | `grounded_stance` | `79` | `60` | **`L`** | `photogrammetry_individual` | low crouched body ~50mm at head, Tail Blade sweeps upward to ~79mm total height x ~60mm wide on 48x42mm hex base |
| `ST01-U04` | `ST01` | **Char's Zaku II** | 17.5 | `48x42` | `vertical_flight_peg` | `65` | `49` | **`M`** | `photogrammetry_individual` | compact ~65mm total height (~49mm body on center flight peg, bazooka top highest) x ~49mm wide on 48x42mm hex base; noticeably shorter than Vidar (~93mm) and Epyon (~111mm) |
| `ST01-U05` | `ST01` | **Gundam Epyon (EW)** | 17.4 | `48x42` | `toe_tip_stance` | `111` | `71` | **`XL`** | `photogrammetry_individual` | towering ~111mm total height (~52mm body on toe-tip + huge vertical green Beam Sword) x ~71mm wide; nearly 2x taller than PA01 RX-78-2 and ~1.7x taller than Char's Zaku II |
| `ST01-U06` | `ST01` | **Gundam Vidar** | 18.5 | `48x42` | `vertical_flight_peg` | `93` | `62` | **`XL`** | `photogrammetry_individual` | tall ~93mm total height on high vertical flight peg + raised Handgun x ~62mm wide; ~1.4x taller than Char's Zaku II (~65mm) |
| `PA01-U01` | `PA01` | **Gundam** | 18.0 | `48x42` | `grounded_stance` | `56` | `57` | **`M`** | `photogrammetry_individual` | benchmark ~56mm tall (~52mm standing 18m MS + 4mm hex base) x ~57mm wide; ~12mm taller than a 44mm Mr. Hobby paint jar and ~2.8x a 20mm D10 die |
| `PA01-U02` | `PA01` | **Guncannon** | 17.5 | `48x42` | `sculpted_terrain_mound` | `32` | `50` | **`XS`** | `photogrammetry_individual` | lowest-profile MS at ~32mm tall x ~50mm wide lying prone behind sculpted brown rock mound on 48x42mm hex base (~0.57x height of PA01 RX-78-2) |
| `PA01-U03` | `PA01` | **Guntank** | 15.0 | `48x42` | `grounded_stance` | `65` | `51` | **`M`** | `photogrammetry_individual` | tank hull/head ~42mm tall, angled twin shoulder cannons reach ~65mm total height x ~51mm wide on 48x42mm hex base |
| `EX01-U01` | `EX01` | **Unicorn Gundam (Destroy Mode)** | 21.7 | `48x42` | `angled_heel_peg` | `72` | `79` | **`L`** | `photogrammetry_individual` | large 21.7m UC suit ~72mm tall on angled heel peg x ~79mm wide with sweeping pink Beam Saber slash arc extending past its 48x42mm hex base |
| `EX01-U02` | `EX01` | **Torohachi** | 3.8 | `48x42` | `vertical_flight_peg` | `38` | `47` | **`XS`** | `photogrammetry_individual` | upscaled petite mobile suit (~1/180-1/200): ~20mm yellow cockpit pod suspended on peg for ~38mm total height x ~47mm wide; ~half the height of Unicorn Destroy Mode |
| `EX01-U03` | `EX01` | **Delta Plus** | 19.6 | `48x42` | `angled_heel_peg` | `53` | `65` | **`S`** | `photogrammetry_individual` | ~53mm tall on angled rear peg x ~65mm wide with long Beam Rifle overhanging left beyond its 48x42mm hex base |
| `EX02-U01` | `EX02` | **Gundam Aerial** | 18.0 | `48x42` | `short_riser_peg` | `64` | `63` | **`M`** | `photogrammetry_individual` | ~64mm tall on short ankle peg x ~63mm wide with Escutcheon shield on 48x42mm hex base; ~1.14x PA01 RX-78-2 |
| `EX02-U02` | `EX02` | **Gundam Pharact** | 18.2 | `48x42` | `angled_heel_peg` | `88` | `59` | **`L`** | `photogrammetry_individual` | tall ~88mm total height (angled foot peg + upward-aimed long Beam Arquebus) x ~59mm wide on 48x42mm hex base |
| `EX02-U03` | `EX02` | **Darilbalde** | 18.7 | `48x42` | `vertical_flight_peg` | `65` | `54` | **`M`** | `photogrammetry_individual` | ~65mm tall on vertical leg peg x ~54mm wide with flared shoulder shields on 48x42mm hex base |
| `DX01-U01` | `DX01` | **Gundam** | 18.0 | `48x42` | `grounded_stance` | `53` | `68` | **`S`** | `photogrammetry_lineup` | ~53mm tall wide-striding pose x ~68mm wide with dual Hyper Bazookas overhanging 48x42mm hex base |
| `DX01-U02` | `DX01` | **Guncannon** | 17.5 | `48x42` | `grounded_stance` | `50` | `48` | **`S`** | `photogrammetry_lineup` | ~50mm tall kneeling Guncannon x ~48mm wide aiming Beam Rifle on 48x42mm hex base (taller than PA01 prone sculpt) |
| `DX01-U03` | `DX01` | **Guntank** | 15.0 | `48x42` | `sculpted_terrain_mound` | `75` | `50` | **`L`** | `photogrammetry_lineup` | ~75mm total height on rocky mound + elevated twin cannons x ~50mm wide on 48x42mm hex base |
| `DX01-U04` | `DX01` | **GM** | 18.0 | `48x42` | `short_riser_peg` | `63` | `75` | **`M`** | `photogrammetry_lineup` | ~63mm tall leaping GM x ~75mm wide with wide curved pink Beam Saber arc overhanging its 48x42mm hex base |
| `DX01-U05` | `DX01` | **Ball** | 12.8 | `48x42` | `twin_pod_shared_base` | `49` | `49` | **`S`** | `photogrammetry_lineup` | twin RB-79 Ball space pods sharing ONE 48x42mm hex base, ~49mm total height to upper cannon/booster |
| `DX01-U06` | `DX01` | **White Base** | 262.0 | `~105x84 (3-hex)` | `twin_peg_carrier` | `72` | `90` | **`MULTI-HEX`** | `photogrammetry_lineup` | compressed fleet scale (~1/2500): ~105-115mm long x ~72mm tall carrier suspended on twin pegs over a 3-hex joined black base cluster |
| `DX01-U07` | `DX01` | **Zaku I** | 17.5 | `48x42` | `grounded_stance` | `59` | `53` | **`M`** | `photogrammetry_lineup` | ~59mm tall leaping Zaku I x ~53mm wide carrying Bazooka on 48x42mm hex base |
| `DX01-U08` | `DX01` | **Rick Dom** | 18.6 | `48x42` | `vertical_flight_peg` | `73` | `49` | **`L`** | `photogrammetry_lineup` | bulky ~73mm tall Rick Dom on flight peg (heavy skirt + shoulder Giant Bazooka) x ~49mm wide on 48x42mm hex base |
| `DX01-U09` | `DX01` | **Zeong** | 23.0 | `48x42` | `vertical_flight_peg` | `88` | `93` | **`L`** | `photogrammetry_lineup` | massive 23m Zeong ~88mm tall on flight peg x ~93mm wide with spread mega-particle arms extending well beyond its 48x42mm hex base |
| `DX01-U09A` | `DX01` | **Zeong Head** | 5.0 | `48x42` | `exhaust_plume_peg` | `65` | `52` | **`M`** | `photogrammetry_lineup` | detached Zeong Head blasting atop tall orange-yellow exhaust plume for ~65mm total height x ~52mm wide on 48x42mm hex base |
| `DX01-U10` | `DX01` | **Zaku Minelayer** | 17.5 | `48x42` | `grounded_stance` | `62` | `47` | **`M`** | `photogrammetry_lineup` | ~62mm tall Zaku Minelayer x ~47mm wide with bulky mine backpack on 48x42mm hex base |
| `DX01-U11` | `DX01` | **Oggo** | 12.0 | `48x42` | `twin_pod_shared_base` | `63` | `57` | **`M`** | `photogrammetry_lineup` | twin Oggo pods staggered vertically on ONE 48x42mm hex base, reaching ~63mm total height x ~57mm wide |
| `DX01-U12` | `DX01` | **Musai** | 234.0 | `~88x48 (2-hex)` | `twin_peg_carrier` | `68` | `86` | **`MULTI-HEX`** | `photogrammetry_lineup` | compressed fleet scale (~1/2400): ~95-105mm long x ~68mm tall Zeon Musai cruiser on twin pegs over a 2-hex joined black base cluster |
| `DX02-UNNUMBERED-STRIKE-LG` | `DX02` | **Strike Gundam** | 17.7 | `48x42` | `grounded_stance` | `54` | `48` | **`S`** | `photogrammetry_lineup` | ~54mm tall wide-stanced base Strike Gundam x ~48mm wide with Armor Schneider knives on 48x42mm hex base |
| `DX02-UNNUMBERED-AILE-STRIKE` | `DX02` | **Aile Strike Gundam** | 17.7 | `48x42` | `angled_heel_peg` | `70` | `66` | **`L`** | `photogrammetry_lineup` | ~70mm tall leaping Aile Strike on ankle peg x ~66mm wide with flared Aile wings on 48x42mm hex base |
| `DX02-UNNUMBERED-LAUNCHER-STRIKE` | `DX02` | **Launcher Strike Gundam** | 17.7 | `48x42` | `short_riser_peg` | `60` | `66` | **`M`** | `photogrammetry_lineup` | ~60mm tall Launcher Strike x ~66mm wide with long green Agni cannon extending past 48x42mm hex base |
| `DX02-UNNUMBERED-SWORD-STRIKE` | `DX02` | **Sword Strike Gundam** | 17.7 | `48x42` | `grounded_stance` | `57` | `67` | **`M`** | `photogrammetry_lineup` | ~57mm tall Sword Strike x ~67mm wide holding long glowing-pink Schwert Gewehr horizontally across 48x42mm hex base |
| `DX02-UNNUMBERED-BUSTER` | `DX02` | **Buster Gundam** | 18.9 | `48x42` | `grounded_stance` | `56` | `50` | **`M`** | `photogrammetry_lineup` | ~56mm tall grounded Buster Gundam x ~50mm wide aiming combined launcher rifle on 48x42mm hex base |
| `DX02-UNNUMBERED-BLITZ` | `DX02` | **Blitz Gundam** | 18.6 | `48x42` | `grounded_stance` | `60` | `53` | **`M`** | `photogrammetry_lineup` | ~60mm tall Blitz Gundam x ~53mm wide with Trikeros shield on 48x42mm hex base |
| `DX02-UNNUMBERED-AEGIS` | `DX02` | **Aegis Gundam** | 18.9 | `48x42` | `angled_heel_peg` | `61` | `48` | **`M`** | `photogrammetry_lineup` | ~61mm tall crimson Aegis leaping on angled ankle peg x ~48mm wide on 48x42mm hex base |
| `DX02-UNNUMBERED-DUEL` | `DX02` | **Duel Gundam Assault Shroud** | 17.5 | `48x42` | `angled_heel_peg` | `76` | `75` | **`L`** | `photogrammetry_lineup` | ~76mm tall armored Duel Assault Shroud x ~75mm wide with extended rifle & shoulder Shiva cannon |
| `DX02-UNNUMBERED-SKYGRASPER` | `DX02` | **Skygrasper** | 11.5 | `48x42` | `exhaust_plume_peg` | `42` | `47` | **`XS`** | `photogrammetry_lineup` | ~42mm tall Skygrasper support fighter banking atop blue exhaust plume on 48x42mm hex base |
| `DX02-UNNUMBERED-MOEBIUS-ZERO` | `DX02` | **Moebius Zero** | 13.0 | `48x42` | `exhaust_plume_peg` | `62` | `52` | **`M`** | `photogrammetry_lineup` | ~62mm tall Moebius Zero banking vertically atop blue thruster plume x ~52mm wide on 48x42mm hex base |
| `DX02-UNNUMBERED-ARCHANGEL` | `DX02` | **Archangel** | 345.0 | `~105x84 (3-hex)` | `twin_peg_carrier` | `51` | `98` | **`MULTI-HEX`** | `photogrammetry_lineup` | compressed fleet scale (~1/3000): ~115-125mm long x ~51mm tall Archangel battleship suspended on twin pegs over a 3-hex joined black base cluster |
| `DX02-UNNUMBERED-CGUE` | `DX02` | **CGUE** | 21.4 | `48x42` | `short_riser_peg` | `57` | `63` | **`M`** | `photogrammetry_lineup` | ~57mm tall CGUE leaping forward x ~63mm wide with flared wing binders on 48x42mm hex base |
| `DX02-UNNUMBERED-ZNO` | `DX02` | **ZnO** | 18.4 | `48x42` | `short_riser_peg` | `53` | `57` | **`S`** | `photogrammetry_lineup` | ~53mm tall amphibious ZnO on peg x ~57mm wide with clawed arms spread on 48x42mm hex base |
| `DX02-UNNUMBERED-LAGOWE` | `DX02` | **LaGOWE** | 16.5 | `48x42` | `grounded_stance` | `61` | `74` | **`M`** | `photogrammetry_lineup` | ~61mm tall quadruped LaGOWE x ~74mm wide with twin back cannons & side wings on 48x42mm hex base |
| `EX03-PREVIEW-U01` | `EX03` | **Gouf** | 18.2 | `48x42` | `grounded_stance` | `55` | `58` | **`M`** | `photogrammetry_individual` | ~55mm tall grounded wide-stanced Gouf x ~58mm wide with curved Heat Rod extending right on 48x42mm hex base |
| `EX03-PREVIEW-U02` | `EX03` | **Magella Attack** | 9.0 | `48x42` | `sculpted_terrain_mound` | `37` | `47` | **`XS`** | `photogrammetry_individual` | compact ~37mm tall Magella Attack tank perched on brown earth ridge x ~47mm wide inside 48x42mm hex base (~0.66x PA01 RX-78-2) |
| `EX03-PREVIEW-U03` | `EX03` | **Magella Top** | 6.5 | `48x42` | `exhaust_plume_peg` | `33` | `49` | **`XS`** | `photogrammetry_individual` | low ~33mm tall pair of flying Magella Top turrets on dark smoke plume x ~49mm wide on 48x42mm hex base |
| `EX04-PREVIEW-U01` | `EX04` | **Wing Gundam** | 16.3 | `48x42` | `vertical_flight_peg` | `64` | `84` | **`M`** | `photogrammetry_individual` | compact 16.3m Wing Gundam hovering on leg peg (~64mm total height) x ~84mm wide with angled Buster Rifle & shield |
| `EX04-PREVIEW-U02` | `EX04` | **Gundam Deathscythe** | 16.3 | `48x42` | `grounded_stance` | `55` | `64` | **`M`** | `photogrammetry_individual` | ~55mm tall grounded Deathscythe x ~64mm wide with sweeping green Beam Scythe overhanging left of 48x42mm hex base |
| `EX04-PREVIEW-U03` | `EX04` | **Gundam Heavyarms** | 16.7 | `48x42` | `grounded_stance` | `54` | `47` | **`S`** | `photogrammetry_individual` | compact 16.7m Heavyarms standing squarely on 48x42mm hex base: ~54mm tall x ~47mm wide (nearly identical in height to PA01 RX-78-2) |
| `EX05-PREVIEW-U01` | `EX05` | **Tallgeese** | 17.4 | `48x42` | `toe_tip_stance` | `65` | `56` | **`M`** | `photogrammetry_individual` | ~65mm tall Tallgeese leaping off right toe x ~56mm wide with Dober Gun angling downward on 48x42mm hex base |
| `EX05-PREVIEW-U02` | `EX05` | **Leo** | 16.2 | `48x42` | `grounded_stance` | `51` | `47` | **`S`** | `photogrammetry_individual` | compact 16.2m Leo grunt: Ground Leo ~51mm tall grounded, Space Leo ~53mm tall on flight peg; fits cleanly inside 48x42mm hex base |
| `EX06-PREVIEW-U01` | `EX06` | **Mighty Strike Freedom Gundam** | 18.9 | `48x42` | `angled_heel_peg` | `78` | `53` | **`L`** | `photogrammetry_lineup` | ~78mm tall leaping Mighty Strike Freedom x ~53mm wide with gold/white Proud Defender wings flared high on 48x42mm hex base |
| `EX06-PREVIEW-U02` | `EX06` | **Infinite Justice Gundam Type II** | 18.9 | `48x42` | `angled_heel_peg` | `66` | `54` | **`M`** | `photogrammetry_lineup` | ~66mm tall leaping Infinite Justice Type II x ~54mm wide with X-wing backpack flared on 48x42mm hex base |
| `EX07-PREVIEW-U01` | `EX07` | **GQuuuuuuX (Omega Psycommu)** | 18.0 | `48x42` | `toe_tip_stance` | `76` | `58` | **`L`** | `photogrammetry_lineup` | ~76mm tall dynamic leaping GQuuuuuuX x ~58mm wide swinging yellow heat axe on 48x42mm hex base |
| `EX07-PREVIEW-U02` | `EX07` | **GFReD** | 18.0 | `48x42` | `angled_heel_peg` | `74` | `49` | **`L`** | `photogrammetry_lineup` | ~74mm tall slender GFReD hovering upright on foot peg x ~49mm wide with tall shoulder pods on 48x42mm hex base |
| `EX07-PREVIEW-U03` | `EX07` | **Red Gundam** | 18.0 | `48x42` | `toe_tip_stance` | `61` | `50` | **`M`** | `photogrammetry_lineup` | ~61mm tall Red Gundam leaping on toe x ~50mm wide with Zeon shield & beam saber on 48x42mm hex base |
| `DX03-PREVIEW-U01` | `DX03` | **Burning Gundam (God Gundam)** | 16.6 | `48x42` | `exhaust_plume_peg` | `103` | `65` | **`XL`** | `photogrammetry_lineup` | ~103mm total height launching off dust burst with 6-petal back halo fully flared high x ~65mm wide on 48x42mm hex base |
| `DX03-PREVIEW-U02` | `DX03` | **Gundam Maxter** | 16.5 | `48x42` | `grounded_stance` | `53` | `51` | **`S`** | `photogrammetry_lineup` | ~53mm tall boxer-guard Gundam Maxter standing directly on 48x42mm hex base x ~51mm wide |
| `DX03-PREVIEW-U03` | `DX03` | **Gundam Rose** | 16.2 | `48x42` | `grounded_stance` | `66` | `62` | **`M`** | `photogrammetry_lineup` | ~66mm tall Gundam Rose standing on 48x42mm hex base x ~62mm wide with extended Chevalier saber arm |
| `DX03-PREVIEW-U04` | `DX03` | **Dragon Gundam** | 16.4 | `48x42` | `grounded_stance` | `74` | `57` | **`L`** | `photogrammetry_lineup` | ~74mm tall Dragon Gundam balanced on one leg in high kick pose x ~57mm wide on 48x42mm hex base |
| `DX03-PREVIEW-U05` | `DX03` | **Bolt Gundam** | 16.7 | `48x42` | `grounded_stance` | `58` | `54` | **`M`** | `photogrammetry_lineup` | ~58mm tall crouching Bolt Gundam slamming fist into 48x42mm hex base x ~54mm wide |
| `DX03-PREVIEW-U06` | `DX03` | **Master Gundam** | 16.7 | `48x42` | `grounded_stance` | `62` | `68` | **`M`** | `photogrammetry_lineup` | ~62mm tall wide-stanced Master Gundam x ~68mm wide with red-black wings and glowing Darkness Finger sphere on 48x42mm hex base |
| `DX03-PREVIEW-U07` | `DX03` | **Dark Gundam (Devil Gundam)** | 23.9 | `~135x115 (multi-hex boss)` | `multi_hex_cluster` | `133` | `116` | **`MULTI-HEX`** | `photogrammetry_lineup` | giant Devil/Dark Gundam Boss rising on multi-hex base cluster (~133mm tall x ~116mm wide, >2.3x taller than a standard MS; mobile variant sits on 2-hex base ~105mm tall) |
| `ST01-U02 (Promo / ST1-U002)` | `PR` | **Wing Gundam Zero (EW)** | 16.7 | `48x42` | `vertical_flight_peg` | `67` | `77` | **`L`** | `photogrammetry_individual` | identical sculpt to ST01-U02: ~67mm tall on vertical flight peg x ~77mm wide wingspan on 48x42mm hex base |

### Additional Preview Sets (`SC01`, `EX08`–`EX11` — Not Yet Individual Rows in `units.csv`)

| Preview ID | Set | Unit Name | Canon (m) | Base Footprint | Mount Type | Total H (mm) | Max W (mm) | Tier | Method | Prompt Scale Cue |
| :--- | :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| `SC01-PREVIEW-01` | `SC01` | **Zaku II (Bazooka Debris Diorama)** | 17.5 | `48x42` | `sculpted_terrain_mound` | `60` | `55` | **`M`** | `photogrammetry_lineup` | ~60mm tall kneeling green Zaku II atop angled debris ramp on 48x42mm hex base |
| `SC01-PREVIEW-02` | `SC01` | **Char's Zaku II (Machine Gun + Buggy)** | 17.5 | `48x42` | `grounded_stance` | `58` | `47` | **`M`** | `photogrammetry_lineup` | ~58mm tall standing Char's Zaku II beside miniature yellow/red buggy & rock mound on 48x42mm hex base |
| `SC01-PREVIEW-03` | `SC01` | **Zaku II (Heat Hawk over Wreckage)** | 17.5 | `48x42` | `grounded_stance` | `76` | `47` | **`L`** | `photogrammetry_lineup` | ~76mm tall Zaku II raising Heat Hawk high over destroyed Guncannon torso on 48x42mm hex base |
| `EX08-PREVIEW-01` | `EX08` | **Sazabi** | 25.6 | `~88x48 (2-hex)` | `short_riser_peg` | `87` | `96` | **`MULTI-HEX`** | `photogrammetry_lineup` | massive 25.6m Sazabi on 2-hex joined base (~88mm base width): ~87mm tall x ~96mm wide, noticeably bulkier than Nu Gundam |
| `EX08-PREVIEW-02` | `EX08` | **Nu Gundam** | 23.0 | `48x42` | `short_riser_peg` | `88` | `47` | **`L`** | `photogrammetry_lineup` | tall 23.0m Nu Gundam ~88mm tall to top of Fin Funnel wing (~62mm at head) x ~47mm wide on 1-hex 48x42mm base |
| `EX08-PREVIEW-03` | `EX08` | **Axis Asteroid (Thruster Module)** | 5000.0 | `48x42` | `angled_heel_peg` | `66` | `51` | **`M`** | `photogrammetry_lineup` | symbolic scenario objective piece: ~66mm tall x ~51mm wide green rock chunk with 4 orange thrusters on angled peg over 48x42mm hex base |
| `EX09-PREVIEW-01` | `EX09` | **RB-79 Ball (Twin Blue Pods)** | 12.8 | `48x42` | `twin_pod_shared_base` | `45` | `57` | **`S`** | `photogrammetry_lineup` | ~45mm tall twin pale-blue Ball pods sharing ONE 48x42mm hex base |
| `EX09-PREVIEW-02` | `EX09` | **RX-78-2 Gundam (Beam Javelin)** | 18.0 | `48x42` | `short_riser_peg` | `86` | `55` | **`L`** | `photogrammetry_lineup` | ~86mm tall to top of pink Beam Javelin star tip (~58mm at head) x ~55mm wide on 48x42mm hex base |
| `EX09-PREVIEW-03` | `EX09` | **GM (Mint-Green Beam Spray Gun)** | 18.0 | `48x42` | `short_riser_peg` | `64` | `52` | **`M`** | `photogrammetry_lineup` | ~64mm tall leaping mint-green GM on 48x42mm hex base |
| `EX10-PREVIEW-01` | `EX10` | **Zeta Gundam (Hyper Mega Launcher)** | 19.8 | `48x42` | `short_riser_peg` | `115` | `64` | **`XL`** | `photogrammetry_lineup` | towering ~115mm total height to tip of long Hyper Mega Launcher + pink beam (~60mm body) x ~64mm wide on 48x42mm hex base |
| `EX10-PREVIEW-02` | `EX10` | **Zeta Gundam (Waverider)** | 19.8 | `48x42` | `exhaust_plume_peg` | `58` | `47` | **`M`** | `photogrammetry_lineup` | ~58mm tall banking Waverider flight form on green smoke plume over 48x42mm hex base |
| `EX10-PREVIEW-03` | `EX10` | **Hyaku-Shiki** | 19.2 | `48x42` | `exhaust_plume_peg` | `77` | `51` | **`L`** | `photogrammetry_lineup` | ~77mm tall metallic gold Hyaku-Shiki leaping off plume base x ~51mm wide on 48x42mm hex base |
| `EX10-PREVIEW-04` | `EX10` | **Nemo** | 18.5 | `48x42` | `exhaust_plume_peg` | `59` | `48` | **`M`** | `photogrammetry_lineup` | ~59mm tall emerald-green/navy Nemo standing on smoke tuft over 48x42mm hex base |
| `EX11-PREVIEW-01` | `EX11` | **Gundam RG XARX-ZERO** | 18.0 | `48x42` | `short_riser_peg` | `79` | `50` | **`L`** | `photogrammetry_lineup` | ~79mm tall leaping off pipe-pillar riser with twin pink slash blades on 48x42mm hex base |
| `EX11-PREVIEW-02` | `EX11` | **Orange Winged Drone / MA** | 15.0 | `48x42` | `short_riser_peg` | `53` | `52` | **`S`** | `photogrammetry_lineup` | ~53mm tall sleek orange winged mobile armor hovering low over 48x42mm hex base |
