# Gundam Assemble — Competitive Team Composition, Tactics Deckbuilding & Strategy Playbook

> **Last Verified:** December 29, 2026
> **Card Pool Audited:** All **25 playable 3v3 Mobile Suits** & **75 standard-legal Tactics Cards** across `ST01`, `PA01`, `EX01`, `EX02`, and `DX01` *(plus `EX03`/`EX04` preview impact; excludes 2 Carriers `White Base`/`Musai`, 1 Sub-Unit `Zeong Head`, and 6 `Operation Star One`-only Tactics Cards `DX01-T31`–`T36`)*.
> **Sources Synthesized:** Official Core Rulebook (`Ver. 1.3`, Dec 11, 2026), Challenger Cup Tournament Format (`v1.0`/`v1.1`), OPRG (`v1.0.1`), `alphaside.tech` ranked competitive meta (Top 20 & 140+ game player reports), Japanese competitive Timeline analysis (`note.com`), and exact Python hypergeometric + D10 math computed against [`database/master_database.json`](master_database.json).

Use this playbook alongside [`CHALLENGER_CUP_COMPETITIVE_RULES.md`](CHALLENGER_CUP_COMPETITIVE_RULES.md), [`MAP_STRATEGY_AND_UNIT_PICK_DECISIONS.md`](MAP_STRATEGY_AND_UNIT_PICK_DECISIONS.md), and [`SYNERGY_MATRIX_AND_REEL_IDEAS.md`](SYNERGY_MATRIX_AND_REEL_IDEAS.md) to produce **unique, high-IQ competitive content** for `@tk.tabletop`.

---

## PART 1: COMPETITIVE FOUNDATIONS & META UNIT ROLES

### 1.1 Major Competitive Rule Mythbuster: There Is NO `25 VP` Squad Cap!
- **Official Core Rulebook `v1.3` (p. 41):** *"Select any units of your choice. There is only one restriction: you cannot include multiple copies of a unit with the exact same unit card number in your squad unless those units are Mass Produced."*
- **What VP Actually Is:** VP is **strictly the bounty your opponent scores when they destroy your Mobile Suit** — NOT a squad-building point limit!
- **Why This Matters Competitively:** Running a `30 VP` triple-carry squad (`Unicorn 10 + Aerial 10 + Barbatos 10`) is 100% legal, **but** every death hands your opponent `10 VP` (equivalent to 5 Garrisons or 2 whole Objectives!). Conversely, fielding low-VP efficiency monsters (`Rick Dom 6`, `GM 6`, `Ball 5`, `Zaku I 5`, `Torohachi 5`, `Char's Zaku II 7`, `Vidar 7`) denies bounty swings AND activates the devastating **`Underdog Strike` (`+4 Str`)** + **`Grunt's Guard` (`-4 Dmg`)** engine!

### 1.2 Complete 25-Unit Efficiency Matrix (Ranked by `HP/VP` Bounty Durability)
*Exact metrics computed from `master_database.json` (`ST01`–`DX01`, 3v3 Mobile Suits). Max Activations assumes 2 Phases = 20 Rounds using all-`TL 2` actions.*

| Unit ID | Mobile Suit | Set | HP | VP | **HP/VP** | Start TL | Max Acts (`TL2`) | TL2 Str / Rng | Primary Traits *(White-Tag Unlocks)* |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| `DX01-U05` | **Ball** *(Tactical Pod)* | `DX01` | 10 | 5 | **`2.00`** | 2 | 10 | `3 / R3` | **Earth Federation**, Mass Produced |
| `DX01-U08` | **Rick Dom** *(Charging Bulwark)* | `DX01` | 12 | 6 | **`2.00`** | 3 | 9 | `4 / R1` | **Zeon**, Mass Produced |
| `ST01-U01` | **Gundam** *(Legendary Hero)* | `ST01` | 15 | 8 | **`1.88`** | 2 | 10 | `3 / R2` | **Earth Federation**, Amuro Ray |
| `ST01-U06` | **Gundam Vidar** *(Cold Justice)* | `ST01` | 13 | 7 | **`1.86`** | **1** | 10 | `—` *(TL3)* | *(Tagless)* Gjallarhorn |
| `PA01-U03` | **Guntank** *(Battlefield Bombarder)* | `PA01` | 13 | 7 | **`1.86`** | 2 | 10 | `2 / R4` | **Earth Federation**, Hayato |
| `DX01-U07` | **Zaku I** *(Early Prototype)* | `DX01` | 9 | 5 | **`1.80`** | **1** | 10 | `3 / R1` | **Zeon**, Mass Produced |
| `DX01-U02` | **Guncannon** *(Bastion of Fire)* | `DX01` | 14 | 8 | **`1.75`** | 2 | 10 | `3 / R3` | **Earth Federation**, Kai Shiden |
| `ST01-U04` | **Char's Zaku II** *(Fast Encounter)* | `ST01` | 12 | 7 | **`1.71`** | 2 | 10 | `4 / R1` | **Zeon**, Char Aznable |
| `PA01-U02` | **Guncannon** *(In Position)* | `PA01` | 12 | 7 | **`1.71`** | 2 | 10 | `3 / SP` | **Earth Federation**, Kai Shiden |
| `EX02-U02` | **Gundam Pharact** *(Silent Hunter)* | `EX02` | 12 | 7 | **`1.71`** | 2 | 10 | `3 / R3` | **Asticassia**, Elan Ceres |
| `DX01-U10` | **Zaku Minelayer** *(Minefield Architect)* | `DX01` | 12 | 7 | **`1.71`** | 2 | 10 | `3 / R1` | **Zeon** |
| `PA01-U01` | **Gundam** *(Elite Mobile Suit / EMS)* | `PA01` | **17** | 10 | **`1.70`** | **1** | 10 | `3 / R1` | **Earth Federation**, Amuro Ray |
| `ST01-U03` | **Barbatos Lupus Rex** *(Final Stand)* | `ST01` | **17** | 10 | **`1.70`** | 2 | 10 | `3 / R1` | *(Tagless)* Tekkadan |
| `DX01-U04` | **GM** *(Federation Backbone)* | `DX01` | 10 | 6 | **`1.67`** | **1** | 10 | `2 / R3` | **Earth Federation**, Mass Produced |
| `ST01-U05` | **Gundam Epyon (EW)** *(Crimson Cataclysm)* | `ST01` | 15 | 9 | **`1.67`** | 3 | 9 | `3 / R2` | *(Tagless)* OZ, White Fang |
| `EX02-U03` | **Darilbalde** *(Frontline Duelist)* | `EX02` | 13 | 8 | **`1.62`** | 3 | 9 | `4 / R2` | **Asticassia**, Guel Jeturk |
| `EX02-U01` | **Gundam Aerial** *(Protective Heroine)* | `EX02` | 16 | 10 | **`1.60`** | **1** | 10 | `3 / R1` | **Asticassia**, Suletta |
| `EX01-U02` | **Torohachi** *(Petite Mobile Suit)* | `EX01` | 8 | 5 | **`1.60`** | **1** | 10 | `3 / R1` | **Earth Federation**, Mass Produced |
| `DX01-U11` | **Oggo** *(Last Reserves)* | `DX01` | 8 | 5 | **`1.60`** | 2 | 10 | `3 / R3` | **Zeon**, Mass Produced |
| `EX01-U03` | **Delta Plus** *(Rapid Response)* | `EX01` | 11 | 7 | **`1.57`** | 2 | 10 | `3 / R3` | **Earth Federation + Londo Bell** *(14 cards!)* |
| `DX01-U03` | **Guntank** *(Long-Range Support)* | `DX01` | 11 | 7 | **`1.57`** | 3 | 9 | `3 / SP` | **Earth Federation**, Hayato |
| `DX01-U01` | **Gundam** *(Committed to the End)* | `DX01` | 12 | 8 | **`1.50`** | 4 | 9 | `4 / R3` | **Earth Federation**, Amuro Ray |
| `DX01-U09` | **Zeong** *(Zeon's Final Weapon)* | `DX01` | 13 | 9 | **`1.44`** | 3 | 9 | `4 / R2` | **Zeon**, Char Aznable |
| `EX01-U01` | **Unicorn Gundam** *(Laplace's Guardian)* | `EX01` | 14 | 10 | **`1.40`** | 3 | 9 | `4 / R1` | **Earth Federation + Londo Bell** *(14 cards!)* |
| `ST01-U02` | **Wing Gundam Zero (EW)** *(Wing of Destr.)* | `ST01` | 12 | 9 | **`1.33`** | 3 | 9 | `4 / R1` | *(Tagless)* G Team *(EX04 support coming)* |

### 1.3 Consensus Competitive Tier List & Exact Counterplay (Alphaside Ranked + `DX01` Meta)

| Tier | Units | Why They Dominate | Exact Competitive Counterplay (How to Beat Them!) |
| :---: | :--- | :--- | :--- |
| **S** | **Char's Zaku II** (`ST01-U04`), **Gundam Vidar** (`ST01-U06`), **Gundam [EMS]** (`PA01-U01`) | **Zero-weakness universal staples.** *Char* does everything (6-hex Dash, 1-dmg Garrison/RWS kick, Upgrade strip, best Signature `Crimson Execution`, 7 VP, unlocks Zeon splash). *Vidar* is `TL 1`, `7 VP`, 13 HP, zero Energy reliance, massive `8d` Burst Saber + Objective capture Sig. *EMS* is `TL 1`, `17 HP`, `Challenge` bodyguard, free 3-die reroll force-multiplier, unlocks Earth Federation splash (highest winrate/playrate on Alphaside ranked!). | • **Vs Char:** Deny flank Garrisons early; apply **`Slow`** (shuts down Advance + Dash reach); punish `12 HP` with `Fracture` burst.<br>• **Vs Vidar:** Keep objectives split so `AV Type-E` stays offline; use `Quick Block` / `Defensive Matrix` against his `TL 3` Handguns (`-4 dmg` blanks the repeat!).<br>• **Vs EMS:** Ignore him and attack his carry **outside Range 2** (breaks `Challenge` swap range) OR use **AoE attacks** (`Wing Zero`, `Epyon War Edge`, `Guntank`) which cannot be stopped by `Challenge`! |
| **S-** | **Unicorn Gundam** (`EX01-U01`) | **Highest ceiling + Rule-Breaker.** `Newtype Destroyer` shuts off **both** enemy Unit Response abilities AND Response Tactics Cards! Unlocks **14 White-Tag cards** (`Earth Federation` + `Londo Bell`). Snowballs to 1-shot territory with Upgrades. | **Hard-countered by Upgrade Destruction** (`Dismantle` destroys ALL Upgrades at once!, `Breaker Sweep` destroys 2, `Breaking Blow`, `Neutralize`, `Char Checkmate`) AND **`Operation Shattered Vortex` Pulse 3**! Punish its slow `TL 3` & fragile `14 HP / 10 VP` (`1.40 HP/VP`) before it stacks Shields! |
| **A** | **Gundam Aerial** (`EX02-U01`), **Darilbalde** (`EX02-U03`), **Barbatos Lupus Rex** (`ST01-U03`), **Gundam Epyon (EW)** (`ST01-U05`), **Zeong** (`DX01-U09`), **Zaku Minelayer** (`DX01-U10`), **DX01 Guncannon** (`DX01-U02`) | **Synergy & Engine Powerhouses.** *Aerial* (`TL 1`, `16 HP`, `Challenge`, guaranteed Crit `Permet Burst`) + *Darilbalde* (`Ísvara Assault` cross-map teleport ignores Impassable Terrain!) dominate *Operation Lockdown*. *Zeong* `+1` non-combat aura supercharges Mines, Char Kick, Rick Dom, and `Zeonic Devotion`. *DX01 Guncannon* `Reactive Fire` (`2 dmg` on enemy ending movement adjacent — even via Push/Pull!) punishes melee rush. *Barbatos* (`17 HP`, `TL 2`, Pull) & *Epyon* (`9–10d` into debuffs) are brutal frontline bruisers. | • **Vs WFM (`EX02`):** Farm enemy RWS tokens for **easy 2 VP each** (Char's Dash + Kick or AoE kills RWS effortlessly!) and use `Unicorn` to blank `BIT Shield`/`Linked Strike` Responses.<br>• **Vs Zeong Hazard:** Stay outside `4 hexes` of Zeong's aura or focus-fire Zeong (`13 HP`, `TL 3`, `9 VP`) first — removing Zeong cuts the whole team's chip damage in half!<br>• **Vs Barbatos/Epyon:** **`Slow`** completely neuters melee-only threats (`Pharact`, `Pin Down`, `Colony Suppression`). |
| **B** | **Delta Plus** (`EX01-U03`), **Gundam Pharact** (`EX02-U02`), **Rick Dom** (`DX01-U08`), **GM** (`DX01-U04`), **ST01 Gundam** (`ST01-U01`), **DX01 Gundam** (`DX01-U01`), **Zaku I** (`DX01-U07`), **Wing Zero (EW)** (`ST01-U02`) | **Map/Role Specialists & High-Value Flexes.** *Delta Plus* (`14` White-Tag unlocks!) is A/S-tier on open mobility maps (*Sleeping Leviathan*). *Rick Dom* (`2.00 HP/VP`, `Three-Pronged Assault` team pile-on) & *GM* (`TL 1`, `6 VP`, `Bold Stand` Range-4 Challenge!) are elite low-VP role-players for Challenger Cup 12-unit rosters. *Wing Zero* punishes clumped brawls (`7+` Crit `Zero System`) but suffers `1.33 HP/VP` fragility. | • **Vs Wing Zero:** Spread units so Twin Buster Rifle can never hit 2+ units; kill its `12 HP` for an easy `9 VP` swing.<br>• **Vs Rick Dom / GM / Zaku I:** Don't waste `TL 4` attacks chasing `5–6 VP` units when `8 VP` Objectives are open! |
| **C / Niche** | **Torohachi** (`EX01-U02`), **Ball** (`DX01-U05`), **Oggo** (`DX01-U11`), **PA01 Guncannon** (`PA01-U02`), **PA01/DX01 Guntank** (`PA01-U03`/`DX01-U03`) | **Specialist Engine Pieces.** *Torohachi* (`TL 1`, `5 VP`, `Earth Federation`) enables the **Shield-Transfer Reactivation loop** and Garrison-sweeping (`Critical Rescue`), but collapses if enemy strips Upgrades. *Ball* (`2.00 HP/VP`) & *Oggo* (`+1`/`+2` non-combat ping after every ally attack!) shine as cheap VP-denial / Challenger Cup 4th-slot tech. *Guntanks* (`Ignores LoS`, card draw, Objective auto-capture `Dig In`) gain huge value on *Operation Lockdown* & *Shattered Vortex*. | Focus the actual carry rather than feeding activations into a `5 VP` support pod, OR sweep low-HP `8 HP` units (`Torohachi`, `Oggo`) quickly with cheap chip/AoE for free `5 VP`. |

---

## PART 2: TEAM COMPOSITION FRAMEWORKS (3-UNIT & CHALLENGER CUP 3×4)

### 2.1 The 4 Laws of Competitive Squad Construction
1. **The Start-TL Initiative Law:**
   - First-turn initiative is **NOT random** (unless tied) — it is decided by **lowest Starting Timeline (`Start TL`)**.
   - `Start TL 1` and `Start TL 2` units get up to **10 activations** across 2 Phases (`5 + 5` on TL 2 actions), whereas `Start TL 3` and `Start TL 4` units drop to **9 activations** (`4 + 5`).
   - **Rule of Thumb:** Every competitive squad should include **at least ONE `Start TL 1` unit** (`Vidar`, `Gundam [EMS]`, `Aerial`, `GM`, `Zaku I`, `Torohachi`) so you control Round 1 token grabs (nearest Energy, Upgrades, and Garrisons) and force the opponent to react. Never run three `TL 3–4` units together unless you have an extreme late-phase plan!
2. **The Tag-Economy Law (NEVER Stack 3 Tagless Units!):**
   - Only **4 released units have ZERO White-Tag Faction pools**: `Gundam Vidar`, `Barbatos Lupus Rex`, `Gundam Epyon (EW)`, and `Wing Gundam Zero (EW)` *(until `EX04` G Team releases)*.
   - **Always pair tagless carries with at least ONE Faction-Splash anchor** (`Gundam [EMS]` = 9 Fed cards, `Char's Zaku II` = 7 Zeon cards, `Aerial` = 5 Asticassia cards, or **`Unicorn` / `Delta Plus` = 14 Fed + Londo Bell cards!**).
   - This is **critical in Challenger Cup**, because there are only **24 Generic Tactics Cards** in the entire game across 36 required slots!
3. **The Garrison-Killer Threshold Law (`TL 2` Reliability):**
   - Enemy Garrisons have `1 HP` and award **`2 VP` instantly** when damaged — the single most efficient VP-per-TL action in the game.
   - Using a `TL 2` attack to snipe a Garrison preserves your maximum `10` activations per game:
     - `TL 2 Str 4` (`Char's Zaku II`, `Unicorn`, `Darilbalde`, `Rick Dom`, `Zeong`, `Wing Zero`, `DX01 Gundam`): **`99.19%`** kill rate!
     - `TL 2 Str 3` (`EMS`, `Aerial`, `Delta Plus`, `Pharact`, `Barbatos`, `Epyon`, `Ball`, `Oggo`, `Zaku I`): **`97.30%`** kill rate.
     - `TL 2 Str 2` (`GM`, `PA01 Guntank`): **`91.00%`** kill rate (whiffs nearly 1 in 10 times!).
   - **Rule of Thumb:** Include at least **1 fast flanker with a reliable `TL 2` attack or non-combat ping** (`Char Kick`, `Oggo`, `Drone Assault`) so you never waste a `TL 4` attack on a `1 HP` Garrison!
4. **The Bounty-Budget & Role Triangle Law:**
   - Every balanced 3-unit squad needs three distinct jobs:
     1. **Tempo Flanker / Token Sweeper** (low VP `5–7`, `TL 1–2`, high mobility, farms Garrisons & Upgrades — e.g., `Char's Zaku II`, `Delta Plus`, `GM`, `Torohachi`, `Zaku I`).
     2. **Anchor / Force Multiplier** (protects carries via `Challenge`, grants rerolls/Energy/debuffs, holds center Objective — e.g., `Gundam [EMS]`, `Gundam Aerial`, `DX01 Guncannon`, `Zeong`).
     3. **Closer / Carry Finisher** (converts `Fracture` / Upgrades / Energy into `12–17` damage kills to swing `7–10 VP` in Phase 2 — e.g., `Gundam Vidar`, `Unicorn Gundam`, `Darilbalde`, `Barbatos`, `Epyon`).

### 2.2 Top 6 Competitive 3-Unit Squad Archetypes (With Verified 9-Card Decks)

#### Archetype 1: Alphaside "S-Tier Good Stuff" Tempo (`24 VP` Total · `Avg TL 1.67`)
- **Squad:** `Gundam [EMS]` (`PA01-U01`) + `Gundam Vidar` (`ST01-U06`) + `Char's Zaku II` (`ST01-U04`)
- **Why It's #1 on Ranked:** All three units are independently S-tier, two start at `TL 1` (`EMS`, `Vidar`), zero dead turns, and `EMS` + `Char` unlock **BOTH** `Earth Federation` AND `Zeon` White-Tag splash cards!
- **Optimal 9-Card Deck:**
  1. `Crimson Execution` *(Char Sig)* — Free Dash + Heat Hawk kill/flank swing
  2. `Protective Shot` *(EMS Sig)* — `TL 1` reactive Beam Rifle punishes enemy approaches
  3. `Claiming Vengeance` *(Vidar Sig)* — `TL 2` Objective auto-capture + Crit Disarm
  4. `Formative Strength` *(EF Splash!)* — `+2 Acc / +2 Str` on Vidar's 8d Burst Saber or Char's Bazooka!
  5. `Colony Suppression` *(Zeon Splash!)* — Triggers off `Char Kick` or `Vidar Hunter's Edge` -> auto-**Fracture + Slow**!
  6. `Formation Defense` *(EF Splash!)* — `-3 Dmg` (upgrade over `Quick Block`, beats AoE)
  7. `Defensive Matrix` *(Generic)* — `-4 Dmg` vs any `TL ≤3` attack (blanks Epyon/Darilbalde/Vidar Handguns!)
  8. `Underdog Strike` *(Generic)* — `+4 Str` whenever Vidar (`7 VP`) or Char (`7 VP`) swings at any `8–10 VP` carry!
  9. `Breaking Blow` *(Generic)* — `+2 Str` + strips Unicorn/tank Upgrades before rolling.
- **Game Plan:** Phase 1: `Char` sweeps flank Garrisons (`6-hex` Dash + Kick), `EMS` grabs center + protects `Vidar` (`Challenge` + 3 rerolls). Phase 2: `Char`/`Colony Suppression` applies `Fracture` -> `Vidar` + `Formative Strength` / `Underdog Strike` deletes any `14–17 HP` target in 1 swing.

#### Archetype 2: Witch from Mercury RWS Cross-Map Slingshot (`25 VP` · `Avg TL 2.00`)
- **Squad:** `Gundam Aerial` (`EX02-U01`) + `Darilbalde` (`EX02-U03`) + `Gundam Pharact` (`EX02-U02`) *(or swap `Pharact` -> `Char's Zaku II` for higher floor)*
- **Why It Wins *Operation Lockdown*:** `Bit Assault` + `Ísvara Assault` **teleports Darilbalde across Impassable Terrain** anywhere on the board; `Dismantle` hard-counters Unicorn by deleting **ALL** Upgrades in one Command!
- **Optimal 9-Card Deck:** `Bit Assault`, `Ísvara Assault`, `Cold Silence` *(or `Crimson Execution` if Char)*, `Dismantle`, `Drone Assault`, `BIT Shield` (`-3` to `-6 Dmg`!), `Linked Strike` (`+3` to `+6 Str`!), `Interference Pattern` (AoE Disarm), `Ghost Step` *(or `Quick Block`)*.
- **Key Risk:** Don't feed RWS tokens (`2 VP` each) needlessly — keep RWS positioned behind walls or only deploy aggressively on kill turns.

#### Archetype 3: Unicorn Upgrade-Funnel & Anti-Response Lockdown (`22–27 VP` · `Avg TL 2.00`)
- **Squad:** `Unicorn Gundam` (`EX01-U01`) + `Delta Plus` (`EX01-U03`) + `Torohachi` (`EX01-U02`) *(budget/funnel)* **OR** `Unicorn Gundam` + `Gundam [EMS]` + `Char's Zaku II` *(Alphaside anti-disassemble split)*
- **Why It Dominates:** `Unicorn` shuts down **ALL enemy Response cards & abilities** (`Newtype Destroyer`), turning `Quick Block`, `BIT Shield`, `Defensive Matrix`, `Challenge`, and `Counter Attack` into dead cards! With `Torohachi`, **transferring a flipped Shield Upgrade reactivates it face-up** (Official Glossary rule).
- **Optimal 9-Card Deck:** `Psycho-Frame Overload`, `Swift Appropriation` *(steal enemy Energy + Upgrade!)*, `Special Ops` *(3 Upgrades in 1 Command!)*, `On-Site Integration`, `Target Reacquisition` *(reroll misses + draw 1!)*, `Sayla's Encouragement`, `Formation Defense`, `Full System Burn` *(Speed +3 + Hover for late Objective steals)*, `Ghost Step` *(or `Critical Rescue` if running Torohachi)*.
- **Critical Pro Tip:** Never dump all Upgrades onto Unicorn on Turn 1 vs `Asticassia` (`Dismantle`) or `Breaker Sweep` — spread Shields across `Delta Plus`/`Torohachi` until Unicorn's kill activation, then transfer via `Material Transfer`!

#### Archetype 4: Zeon Non-Combat "Death Zone" (`22–23 VP` · `Avg TL 2.33–2.67`)
- **Squad:** `Zeong` (`DX01-U09`) + `Char's Zaku II` (`ST01-U04`) + `Zaku Minelayer` (`DX01-U10`) *(or `Rick Dom` `DX01-U08` / `Zaku I` `DX01-U07`)*
- **Why It's Lethal:** `Zeong`'s `Judgement of Zeon` adds **`+1` to ALL non-combat damage** within 4 hexes -> `Char Kick` = `2 dmg`, `Space Mines` = `3 dmg` each (`Minefield Cascade` pops multiple mines at once!), `Dominion of Zeong` = `2 dmg` AoE, `Zeonic Devotion` = `2 dmg` per Zeon unit, `Clean Shot` = `2 dmg` + draw 1 card on kill!
- **Optimal 9-Card Deck:** `Crimson Execution`, `Dominion of Zeong`, `Minefield Cascade`, `Clean Shot`, `Zeonic Devotion`, `Colony Suppression` *(turns every non-combat ping into Fracture + Slow!)*, `Zeon Fortification` *(defend `-2 dmg` + reflect `2 dmg` -> `3 dmg` under Zeong!)*, `Zaku Ambush Tactics` *(free reaction shot when enemies enter Range 3!)*, `Through the Debris` *(ignores LoS on *Operation Lockdown*!)*.

#### Archetype 5: Status-Debuff Fracture Execute (`26–29 VP` · `Avg TL 2.00`)
- **Squad:** `Gundam Epyon (EW)` (`ST01-U05`) + `Barbatos Lupus Rex` (`ST01-U03`) + `Gundam [EMS]` (`PA01-U01`) *(or `PA01 Guncannon`)*
- **Why It Works:** `EMS` (or `Guncannon`) unlocks **`Sayla's Encouragement`** (`+2 Energy` when Barbatos takes damage -> fuels `Fight to the End` + `Annihilate` for ZERO Energize turns!) and **`Pin Down`** (auto-Slow + Energy) while applying `Fracture` so **`Epyon`'s `Exploit Weakness` (`+2 Str` vs debuffed enemies)** turns `Beam Sword` (`TL 3`) into **9 dice** and `War Edge` into a **10-dice 5-hex AoE**!
- **Optimal 9-Card Deck:** `Iron-Blooded Tenacity` *(Barbatos cheat-death + free TL 0 swing!)*, `War Edge`, `Protective Shot`, `Sayla's Encouragement`, `Pin Down`, `Formative Strength`, `Armor Shatter`, `Formation Defense`, `Ghost Step`.

#### Archetype 6: Low-VP "Underdog" Bounty-Denial Tempo (`18–20 VP` Total · `Avg TL 1.33–2.00`)
- **Squad:** `Gundam Vidar` (`7 VP`, `TL 1`) + `GM` (`6 VP`, `TL 1`) + `Rick Dom` (`6 VP`, `TL 3`) **OR** `Char's Zaku II` (`7 VP`, `TL 2`)
- **Why It's Unique Meta Tech:** Total squad bounty is only **`18–20 VP`** (vs `27–30 VP` triple-carry teams!). Every single unit in your squad triggers **`Underdog Strike` (`+4 Str`)** and **`Grunt's Guard` (`-4 Dmg` after roll!)** against every `8–10 VP` meta carry (`Unicorn`, `Aerial`, `EMS`, `Barbatos`, `Epyon`, `Zeong`, `Darilbalde`, `Wing Zero`)! Meanwhile `GM` (`Bold Stand`) provides **Range-4 `Challenge` with `-2 Dmg`** to protect `Vidar`!
- **Optimal 9-Card Deck:** `Claiming Vengeance`, `Bold Stand`, `Three-Pronged Assault` *(or `Crimson Execution`)*, `Underdog Strike`, `Grunt's Guard`, `Defensive Matrix`, `Quick Block`, `Formative Strength`, `Colony Suppression` *(or `Pin Down`)*.

---

### 2.3 Challenger Cup Vol. 1 Master 3-Squad Blueprint (12 Units / 36 Unique Cards — ZERO Overlap!)
*100% legal under Challenger Cup Tournament Format (`v1.0`/`v1.1`). Designed so **no solo-tag unit locks >3 cards** (preserving full `4/12 → 3/9` sideboard flexibility!) and **every Top Cut map gets a dedicated specialist**.*

| Pool & Best Top Cut Stage | 4 Registered Mobile Suits *(Flex 4th Marked)* | 12 Unique Registered Tactics Cards *(0 Duplicates Across All 36!)* | Sideboard Cut Logic (`4/12 → 3/9` in 5 Min) |
| :--- | :--- | :--- | :--- |
| **Pool A — *WFM + Vidar Tempo***<br>*(Assign to **Top 4: Operation Lockdown** — Teleports bypass 9 Impassable Terrain!)* | 1. `Gundam Aerial` (`EX02-U01`)<br>2. `Darilbalde` (`EX02-U03`)<br>3. `Gundam Vidar` (`ST01-U06`)<br>4. *Flex:* `Gundam Pharact` (`EX02-U02`) | **Signatures (4):** `Bit Assault`, `Ísvara Assault`, `Claiming Vengeance`, `Cold Silence`<br>**Asticassia (5):** `Dismantle`, `Drone Assault`, `Interference Pattern`, `BIT Shield`, `Linked Strike`<br>**Generic (3):** `Underdog Strike`, `Ghost Step`, `Quick Block` | • **Default Core:** `Aerial + Darilbalde + Vidar` (cut `Pharact` + `Cold Silence` + 2 matchup cards).<br>• **Vs Melee/Unicorn (`Epyon`/`Barbatos`):** Cut `Vidar` + `Claiming Vengeance` + `Underdog Strike` + 1 card -> run **Full 3-RWS WFM** (`Pharact` Slow + `Dismantle`)! |
| **Pool B — *Zeon Non-Combat Death Zone***<br>*(Assign to **Top 8: Sleeping Leviathan** — Char + Rick Dom/Zaku I dominate 8 VP flanks!)* | 1. `Char's Zaku II` (`ST01-U04`)<br>2. `Zeong` (`DX01-U09`)<br>3. `Zaku Minelayer` (`DX01-U10`)<br>4. *Flex:* `Rick Dom` (`DX01-U08`) *(or `Zaku I` `DX01-U07`)* | **Signatures (4):** `Crimson Execution`, `Dominion of Zeong`, `Minefield Cascade`, `Three-Pronged Assault`<br>**Zeon (7):** `Clean Shot`, `Guerrilla Tactics`, `Through the Debris`, `Zeonic Devotion`, `Colony Suppression`, `Zaku Ambush Tactics`, `Zeon Fortification`<br>**Generic (1):** `Grunt's Guard` | • All 4 units are `Zeon` -> **ZERO Faction legality traps!** Any 3-unit combination is 100% legal.<br>• **Vs High-VP Bruisers:** Bench `Zaku Minelayer` (cut `Minefield Cascade`), bring `Rick Dom` (`6 VP` + `Grunt's Guard` + `Three-Pronged Assault`).<br>• **On Choke Maps (*Lockdown* / *Shattered Vortex*):** Bench `Rick Dom`, bring `Zaku Minelayer` + `Minefield Cascade`! |
| **Pool C — *Londo Bell + Fed Bruiser Control***<br>*(Assign to **Final: Shattered Vortex** — Unicorn + EMS dominate Central Singularity & blank Responses!)* | 1. `Unicorn Gundam` (`EX01-U01`)<br>2. `Gundam [EMS]` (`PA01-U01`)<br>3. `Delta Plus` (`EX01-U03`)<br>4. *Flex:* `Barbatos Lupus Rex` (`ST01-U03`) *(or `GM` `DX01-U04` / `Epyon` `ST01-U05`)* | **Signatures (4):** `Psycho-Frame Overload`, `Protective Shot`, `Swift Appropriation`, `Iron-Blooded Tenacity`<br>**Londo Bell (3):** `Special Ops`, `On-Site Integration`, `Target Reacquisition`<br>**Earth Federation (3):** `Formative Strength`, `Sayla's Encouragement`, `Formation Defense`<br>**Generic (2):** `Defensive Matrix`, `Breaking Blow` | • **Tag Safety Verified:** `Unicorn` + `Delta Plus` BOTH carry `Londo Bell` AND `Earth Federation`; `EMS` carries `Earth Federation`. Benching `Barbatos` (cutting `Iron-Blooded Tenacity`) or benching `Unicorn` (vs heavy Upgrade-strip) keeps **every White-Tag card legal**!<br>• **Vs Heavy Upgrade Removal (`Dismantle`/`Breaker Sweep`):** Bench `Unicorn` (`Psycho-Frame Overload`) and run `EMS + Delta Plus + Barbatos` with `Sayla's Encouragement`! |

*(Verification: 12 unique Mobile Suits, 0 overlap; 36 unique Tactics Cards, 0 overlap; uses only `6` of the `24` Generic cards leaving `18` Generic swaps available for local meta tuning!)*

---

## PART 3: TACTICS CARD SELECTION SCIENCE (DECK MATH & TIER LIST)

### 3.1 The 6-of-9 Finite Deck Law (Exact Hypergeometric Probabilities)
Because you draw **3 cards at setup** + **3 cards at the end of Phase 1** = **6 of 9 cards naturally** (no reshuffle; bottom 3 stay unseen unless you draw):

| Deck Building Pattern | Opening Hand (`3 / 9`) | Natural Full Game (`6 / 9`) | With `+1` Card Draw (`7 / 9`) | With `+2` Card Draws (`8 / 9`) | Competitive Takeaway |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Specific 1-of card** *(e.g., Signature)* | **`33.3%`** | **`66.7%`** | `77.8%` | `88.9%` | **1 in 3 games**, your signature card stays buried! Never build a squad that *fails* without 1 specific card. |
| **≥1 of 2 redundant role cards** *(e.g., 2 Upgrade Strips or 2 Defensive Responses)* | **`58.3%`** | **`91.7%`** | `97.2%` | **`100.0%`** | **The Competitive Sweet Spot!** Packing 2 cards for a vital job guarantees you see an answer **91.7%** of games. |
| **≥1 of 3 role cards** *(e.g., 3 Burst or 3 Def Responses)* | **`76.2%`** | **`98.8%`** | **`100.0%`** | **`100.0%`** | Virtually guaranteed (`98.8%`) every match, and `76.2%` in your Phase 1 opening hand! |
| **Drawing BOTH halves of a 2-card combo** | `8.3%` | **`41.7%`** | `58.3%` | `77.8%` | Unreliable (`41.7%`) without card draw! Card-draw effects (`Target Reacquisition`, `White Base Support`, `Clean Shot`, `PA01 Guntank`) are **massive hidden consistency multipliers**. |

### 3.2 The 15 "Secretly Splashable" White-Tag Cards (Competitive Cheat Code!)
Per Official Core Rulebook `v1.3` (pp. 41–42), a **White-Tag (Trait) Tactics Card** requires only **1 unit** in your squad with that trait to be legally included — and **can be used on ANY non-faction unit in your squad** unless the card's effect text itself specifies a faction unit!

| Card ID | Card Name | Type | Required Unit Trait *(1 Unit Unlocks)* | Why Splashing It Breaks the Meta |
| :--- | :--- | :-: | :--- | :--- |
| `PA01-T04` | **Formative Strength** | Response | `Earth Federation` | **`+2 Acc` AND `+2 Str`** on **ANY** ally within Range 3 of another ally (`+3.0` ED on an 8d Vidar/Epyon swing!) |
| `PA01-T05` | **Sayla's Encouragement** | Response | `Earth Federation` | **`+2 Energy`** to **ANY** ally after taking damage (supercharges `Barbatos`, `Epyon`, `Wing Zero`, `Char` with 0 Energize turns!) |
| `DX01-T12` | **Formation Defense** | Response | `Earth Federation` | **`Damage -3`** to **EACH** defender (strictly upgraded `Quick Block` against AoE — works on ANY ally!) |
| `DX01-T07` | **Pin Down** | Command | `Earth Federation` | Auto-**`Slow`** enemy within Range 2 + **`+1 Energy`** to active unit & nearby allies — works on ANY ally! |
| `DX01-T09` | **White Base Support** | Command | `Earth Federation` | Move allied Garrison `2` + auto-Rescue + **Draw 1 card** (if ≥3 Garrisons rescued) — instant `2 VP` + deck thinning! |
| `EX01-T05` | **On-Site Integration** | Command | `Londo Bell` | **ANY** active unit gains **1 Upgrade of your choice** (strictly superior to `Armor Upgrade`, `Thrust Boosters`, AND `Renewed Power`!) |
| `EX01-T08` | **Target Reacquisition** | Response | `Londo Bell` | Reroll any number of misses on **ANY** ally's attack + **Draw 1 card** on 3+ rerolls! |
| `EX01-T06` | **Salvage Systems** | Command | `Londo Bell` | **ANY** active unit Repairs `3` (+`1 Energy` if full HP). |
| `EX02-T07` | **BIT Shield** | Response | `Asticassia` | **`Damage -3`** (`-4` to `-6` near RWS!) to **ANY** defender — gives non-Asticassia carries a second, stronger `Quick Block`! |
| `EX02-T08` | **Linked Strike** | Response | `Asticassia` | **`Strength +3`** (`+4` to `+6` near RWS!) to **ANY** attacker — strictly better `Limiter Release`! |
| `DX01-T25` | **Colony Suppression** | Response | `Zeon` | After **ANY** non-combat damage (`Char Kick`, `Vidar Hunter's Edge`, `Falling`, `Bit Assault`), **Fracture AND Slow** the enemy! |
| `DX01-T27` | **Zeon Fortification** | Response | `Zeon` | **`Damage -2`** on **ANY** defender + reflect **`2` non-combat damage** back to attacker! |
| `DX01-T21` | **Clean Shot** | Command | `Zeon` | **ANY** active unit pings `1` dmg at Range 3 + **Draw 1 card** on kill! |
| `DX01-T22` | **Guerrilla Tactics** | Command | `Zeon` | Move allied Garrison `2` + deal **`2` non-combat damage** to an adjacent enemy! |
| `DX01-T06` | **Federation Advance*** | Command | `Earth Federation` | *(Hybrid)* Moves EF allies 1, AND gives **ANY** active unit's next attack **`Strength +2`**! |

### 3.3 D10 Card Value Math: Why Flat Modifiers Crush Accuracy Debuffs
*Exact D10 combat math (`4+` Hit = `70%`, `9–10` Crit = `20%`; `Accuracy` shifts hit threshold by `±10%` per point and does **NOT** alter Crit odds!):*

| Tactics Card | Timing | Mechanic | Exact Expected Damage Swing | Competitive Verdict |
| :--- | :--- | :--- | :---: | :--- |
| **`Defensive Matrix`** (`DX01-T15`) / **`Grunt's Guard`** (`EX01-T09`) | **After Roll** | Flat `Damage -4` *(conditional)* | **`-4.00` guaranteed** *(≈ deleting `5.7` enemy dice!)* | **S-Tier Defense.** Zero wasted plays because you see the dice first! |
| **`Quick Block`** (`ST01-T09`) / **`Formation Defense`** (`DX01-T12`) / **`BIT Shield`** (`EX02-T07`) | **After Roll** | Flat `Damage -3` *(up to `-6`)* | **`-3.00` to `-6.00` guaranteed** | **S-Tier Defense.** Always outperforms `Field Engineers` (hidden info denies opponent lethal math!). |
| **`Interference`** (`PA01-T09`) | **Before Roll** | `Accuracy -2` (`6+` to hit) | `-0.20 × S` -> only **`-1.40`** on 7d, **`-1.60`** on 8d, **`-2.00`** on 10d | **Math Trap (C-Tier)!** Literally cannot beat `Quick Block` (`-3.0`) unless opponent rolls **16+ dice**, AND doesn't reduce Crits, AND must be committed blind before the roll! |
| **`Armor Shatter`** (`ST01-T04`) / `Fracture` | Command | `+3` flat dmg on next 3+ hit | **`+3.00` guaranteed** *(≈ `+4.3` Strength dice!)* | **A-Tier Burst Setup** (especially into Epyon/Vidar/Unicorn). |
| **`Formative Strength`** (`PA01-T04`) | Before Roll | `Accuracy +2` + `Strength +2` | `0.20×S + 1.80` -> **`+3.20`** on 7d, **`+3.40`** on 8d! | **S-Tier Offense** (beats `Limiter Release` `+2.10` and `Federation Fire` `+2.80` on 6+ dice weapons!). |
| **`Underdog Strike`** (`DX01-T30`) / **`Federation Fire`** (`DX01-T10`) | Before Roll | `Strength +4` | **`+2.80` base** + big Crit-probability jump | **S-Tier Offense** (`Underdog Strike` is Generic!). |
| **`Breaking Blow`** (`ST01-T08`) | Before Roll | `Strength +2` + Destroy 1 Upgrade | **`+1.40`** + removes Shield (`+1.0` eff.) or Strength (`+0.7`/turn) | **S-Tier Utility-Burst** (kills Upgrades *before* target can flip Shields!). |
| **`Neutralize`** (`ST01-T17`, *Errata!*) | **Before Roll** *(Errata)* | `Damage -2` + Destroy 1 Attacker Upgrade | **`-2.00`** + kills Strength Upgrade (`-0.70`) = **`-2.70`+ swing** | **A-Tier Anti-Carry** (official errata moved it to *Before Attack Roll*, so stripping an attacker's Strength Upgrade removes that die before they roll!). |

### 3.4 Optimal 9-Card Deck Slot Architecture & The Response-Lockout Rule
Remember the **Response Lockout Rule**: playing a **Response** Tactics Card on your opponent's turn **forfeits your Tactics Card play on your next activation**!
- **Too many Responses (`5+`):** Hand clogs; you lose proactive Command tempo and get completely blanked by `Unicorn Gundam` (`Newtype Destroyer`).
- **Too few Responses (`0–1`):** Opponents calculate lethal with 100% certainty and snowball freely.
- **Optimal Competitive 9-Card Split:**
  - **2–3 Defensive / Combat Responses** (e.g., `Quick Block` / `Formation Defense` / `Defensive Matrix` / `Grunt's Guard` / `BIT Shield` / `Counter Attack`)
  - **1–2 Offensive Burst Responses** (e.g., `Formative Strength` / `Underdog Strike` / `Linked Strike` / `Breaking Blow` / `Limiter Release`)
  - **1–2 Upgrade-Removal / Disruption Cards** (`Dismantle`, `Breaker Sweep`, `Breaking Blow`, `Neutralize`, `Pin Down`, `Colony Suppression`)
  - **2–3 Proactive Signature / Mobility / Tempo Commands** (`Crimson Execution`, `Bit Assault`, `Ísvara Assault`, `Ghost Step`, `Contest Ground`, `Special Ops`, `White Base Support`)

### 3.5 Challenger Cup `12 → 9` Sideboard Cutting Checklist (5-Minute Pre-Match)
1. **Check Solo-Tag Lock Limit First:** Never cut a Mobile Suit that leaves any of your 9 kept Tactics Cards illegal.
2. **Scout Opponent's Open 4/12 List:**
   - **Opponent has `Unicorn`?** -> Cut excess **Response** cards (blanked by `Newtype Destroyer`!) and **KEEP** proactive **Commands** (`Dismantle`, `Breaker Sweep`, `Ghost Step`, `Contest Ground`, `Pin Down`).
   - **Opponent stacks Upgrades (`Unicorn` / `Torohachi` / `Delta Plus`)?** -> **KEEP** every Upgrade destroyer (`Dismantle`, `Breaker Sweep`, `Breaking Blow`, `Neutralize`).
   - **Opponent is High-VP (`9–10 VP` carries)?** -> **KEEP** `Underdog Strike` & `Grunt's Guard`!
   - **Opponent is Low-VP (`5–7 VP` swarm)?** -> **CUT** `Underdog Strike` & `Grunt's Guard` (dead cards!).
   - **Opponent relies on `TL 2–3` attacks (`Epyon`, `Darilbalde`, `Vidar Handguns`, `EMS`)?** -> **KEEP** `Defensive Matrix` (`-4 Dmg`!).
3. **Scout the Table's Scenario:**
   - *Operation Lockdown* -> **KEEP** `Ghost Step`, `Through the Debris`, `Ísvara Assault`, `Shoulder Bash`.
   - *Operation Shattered Vortex* -> **KEEP** `Contest Ground`, `Ghost Step`, `Quick Block` / `Formation Defense` (surviving Pulse 4's `6 dmg`!), and `Pin Down` (Slowing center contesters before Round 5/10!).

---

## PART 4: HIGH-LEVEL COMPETITIVE STRATEGY & GAMEPLAY MASTERY

### 4.1 The #1 Strategic Truth: Irreversible Resources > Early Kills
Synthesized from top Japanese wargamers (`note.com/amita_miniature`) and Alphaside top-20 ranked players:
- **Why Chasing Early Kills Loses Games:** In Warhammer/Kill Team, killing a model permanently removes enemy actions. In *Gundam Assemble*, **destroyed Mobile Suits respawn 2 Timeline steps later at FULL HP and KEEP all Upgrades!**
- **What IS Permanently Irreversible on the Board:**
  1. **Garrisons (`2 VP` each × 14 tokens = `28 VP` on board!):** Rescuing allied Garrisons needs **zero dice** (`100%` guaranteed `2 VP`); sniping enemy Garrisons with a `TL 2 Str 4` attack is **`99.2%`** guaranteed `2 VP`.
  2. **Upgrades & Energy (`11` tokens):** Permanent stat scaling for the rest of the game; every token you grab denies it from your opponent.
  3. **End-of-Phase Objectives (`5–8 VP` each × 2 Phases = up to `52 VP` in *Sleeping Leviathan* / `46 VP` in *Lockdown* / `50+ VP` in *Shattered Vortex*!):** Objectives stay yours even after you leave!
- **Phase-by-Phase Win Framework:**
  - **Phase 1 (Rounds 1–10) — "Token Harvest & Board Setup":** Prioritize grabbing safe Upgrades/Energy, sweeping Garrisons, and setting up **Rounds 8–10 last-activation Objective captures**. Only attack enemy Mobile Suits in Phase 1 if: (a) you have nothing higher-VP to score, (b) it secures a clean kill for `7–10 VP` + resets their position to spawn, or (c) it stops them from stealing an `8 VP` Objective.
  - **Phase 2 (Rounds 1–10) — "Objective Denial & Lethal Swings":** Once most Garrisons/Upgrades are gone, pivot into **high-VP kills (`8–10 VP` carries)**, **knockbacks off Objectives (`Shoulder Bash`, `Hunter's Edge`, `Toss Away`)**, and **late-round Objective steals (`Contest Ground`, `Claiming Vengeance`, `Dig In`)**.

### 4.2 Timeline Manipulation Mastery (Winning the Turn-Order Chess Match)
1. **Alternating Tie-Break Exploitation (*"Most Recent Actor Goes Last"*):**
   - If you finish activating on `TL 6`, and BOTH players have units on `TL 7`, **your opponent MUST activate first on `TL 7`**!
   - **Pro Technique:** Deliberately land your finisher on the **same TL space** as an enemy unit right *before* another ally activates, forcing the opponent to move first (into your melee/ambush range!) so you get the **uncontested last word** at `TL 9–10`!
2. **The `TL 10` Phase-Skip Trap (Pushing Enemies Out of the Phase):**
   - Any unit pushed past `TL 10` (e.g., via `Pharact Cold Silence` `+1 TL`, `Guncannon Stunning Shot`, or forcing them to spend a `TL 4` weapon at `TL 7`) **loses an entire activation in the current Phase** and cannot contest Objectives before Phase-End scoring!
3. **TL Cost Math (`TL 2` vs `TL 3` vs `TL 4`):**
   - Spending `TL 2` preserves up to `10` total activations; spending `TL 4` effectively trades **1 full future activation** for burst damage. Never fire a `TL 4` nuke unless it threatens lethal, triggers a free `TL 0` follow-up (`Char Zaku Bazooka` free Dash!), or it's already `TL 8–10` at the end of a Phase (where overflowing `TL 10` costs less than mid-phase!).

### 4.3 Status Effect & Positioning Mastery
- **Competitive Status Hierarchy: `Slow` > `Fracture` > `Disarm`:**
  - **`Slow` is King:** Blocks the free `3-hex` **Advance**, forcing the enemy into a brutal binary choice: either spend their Primary Action to **Dash (`2 hexes`) and do NO attack/Rescue**, OR stay stationary! Immediately impacts their *very next* activation regardless of HP (`Pharact`, `Pin Down`, `Colony Suppression`, `Barbatos`).
  - **`Fracture` is #2:** Worth **`+3` guaranteed damage (`+4.3` dice)** on the next 3+ damage attack — turns `7–8d` attacks into consistent one-shots.
  - **`Disarm` is #3:** Great against `Str 7–8` carries right before they activate, especially when applied AoE (`Interference Pattern`) or cross-wall (`PA01 Guntank` + `Aerial Permet Burst`).
- **Hidden Terrain/Knockback Math:** Pushing/pulling an enemy off **High Ground** deals **`2` non-combat damage** (`Falling`), pushing into another unit deals **Collision damage** (amplified by `Zeong` `+1` and `Zaku I Veteran Swing` `+1`!), and pulling an enemy adjacent to `DX01 Guncannon` triggers **`Reactive Fire` (`2` damage)** per Official FAQ Q.41!

### 4.4 Scenario-Specific Competitive Playbooks (Challenger Cup Vol. 1 Maps)
1. **Operation Sleeping Leviathan (`ST01` — Top 8):**
   - **Core Trap:** Beginners brawl in the `5 VP` center fortress while pros win the game on the **`8 VP` left/right flanks** (`16 VP` per Phase!).
   - **Winning Plan:** Send a hyper-mobile flanker (`Char's Zaku II`, `Delta Plus`, `Vidar`) to sweep an `8 VP` outer objective + flank Garrisons, while your tank/brawler anchors the opposite flank or forces a 2v1 on one `8 VP` side.
2. **Operation Lockdown (`DX01` — Top 4):**
   - **Core Trap:** **9 Impassable Terrain** tokens create narrow bottlenecks where slow melee units get traffic-jammed and gunned down.
   - **Winning Plan:** Abuse terrain-ignoring tools (**`Darilbalde` + `Ísvara Assault` teleport**, **`Guntank` Ignores LoS**, **`Through the Debris`**, **`Wing Zero` / `Full System Burn` Hover**, **`Zaku Minelayer` mines in corridors**). Control the **`8 VP` City Center (Obj 1)** with a `16–17 HP` `Challenge` tank (`EMS` / `Aerial`).
3. **Operation Shattered Vortex (`OP01` — Final):**
   - **Core Trap #1 — Instant Flips:** Contesting an enemy-held Objective captures it **immediately** (no neutral step!). Holding Objectives early means nothing if you don't have **late-Phase (`TL 8–10`) activations** or `Contest Ground` / `Claiming Vengeance` to flip them last!
   - **Core Trap #2 — Pulse 4 (`6 Damage` Board Wipe!):** At the end of **Phase 2 Round 10**, the Central Singularity controller deals **`6` non-combat damage** to either *every unit within Range 2* OR *every unit at Range 3+*. Keep carries above **`6 HP`** (or save a Shield/heal/4-node Pulse Immunity!) so you don't hand away `8–10 VP` at the buzzer!
   - **Data Core Math:** Controlling Center on `2 / 3 / 4` Pulses scores `+3 / +6 / +10` bonus VP AND lets you weaponize Pulses (`-1 Speed` vs melee teams on P1R5; `Destroy 1 Upgrade` vs Unicorn on P2R5!).

---

## PART 5: UNIQUE COMPETITIVE CONTENT BANK (`@tk.tabletop` — Team Comp, Tactics Cards & Strategy)

*Designed specifically for high saves, comments, and authority positioning in the Thai & global Gundam Assemble market:*

| # | Format | Hook / Title Idea (Thai + EN Concept) | Unique Data / Strategic Insight Featured |
| :---: | :--- | :--- | :--- |
| 1 | **9:16 Mythbuster Short** (`35s`) | *"เข้าใจผิดกันหมด! Gundam Assemble ไม่มีลิมิต 25 VP — แล้วเลข VP มีไว้ทำอะไร?"* | Official Rulebook v1.3 p.41 (No VP cap!) + `30 VP` carry-spam vs `18 VP` Underdog bounty-denial math (`HP/VP` chart: `Ball`/`Rick Dom` `2.00` vs `Wing Zero` `1.33`). |
| 2 | **9:16 Deck Math Short** (`40s`) | *"รู้ยัง? การ์ด 1 ใน 3 ของเด็คคุณ จะไม่ได้จั่วเลยทั้งเกม! (กฎ 6-of-9)"* | Exact hypergeometric math: `66.7%` 1-of vs **`91.7%`** 2-of-role vs `41.7%` 2-card combo — why card draw (`Target Reacquisition`/`White Base Support`/`Clean Shot`) is secretly broken. |
| 3 | **9:16 Secret Tech Reel** (`45s`) | *"กฎลับที่คนส่วนใหญ่ไม่รู้! การ์ดแท็กขาว 15 ใบนี้ ใช้กับหุ่นข้ามสังกัดได้!"* | White-Tag vs Black-Tag rule + top 5 Splashable cards (`Formative Strength`, `Sayla's Encouragement`, `BIT Shield`, `Colony Suppression`, `Formation Defense`). |
| 4 | **Stat Showdown Short** (`40s`) | *"อย่าโดนหลอก! `Interference` (-2 Acc) vs `Quick Block` (-3 Dmg) ใบไหนกันดาเมจดีกว่า?"* | Exact D10 math proof: `-2 Acc` only saves `1.4–2.0 dmg` BEFORE roll (and doesn't stop Crits!), while `Quick Block` saves `3.0` AFTER roll (`Defensive Matrix` saves `4.0` = `5.7` dice!). |
| 5 | **9:16 Pro Strategy Short** (`40s`) | *"มือใหม่ชอบไล่คิล แต่มือโปรไม่ยิงหุ่นในเฟส 1?! กฎทรัพยากรที่หายแล้วหายเลย"* | Respawn-at-full-HP mechanics vs irreversible Garrisons (`28 VP`) + Upgrades + `8 VP` Objectives. |
| 6 | **9:16 Meta Counter Guide** (`45s`) | *"วิธีแก้ทาง 3 ตัวตึง S-Tier (`Char` / `Vidar` / `Unicorn`) ก่อนลงแข่งจริง!"* | Exact counter-cards & positioning (`Dismantle`/`Breaker Sweep` vs Unicorn; `Defensive Matrix` vs Vidar Handguns; `Slow` vs Char; AoE vs `EMS` Challenge). |
| 7 | **9:16 Hidden Combo Short** (`35s`) | *"ทีมงบต่ำตบตัวท็อป! คอมโบ `Underdog Strike` (+4 เต๋า) + `Grunt's Guard` (-4 ดาเมจ)"* | `Vidar (7 VP)` / `Char (7 VP)` / `Rick Dom (6 VP)` / `GM (6 VP)` triggering `+4 Str` & `-4 Dmg` into every `9–10 VP` carry! |
| 8 | **9:16 Challenger Cup Tech** (`45s`) | *"จัด 3 ทีมแข่ง Challenger Cup อย่างไรไม่ให้การ์ดตัน? (กฎห้ามกองหุ่นไร้แท็ก!)"* | Why stacking `Vidar + Barbatos + Epyon` burns 6+ of your 24 Generics + how `Unicorn` & `Delta Plus` unlock **14 White-Tag cards** from 1 slot! |
| 9 | **9:16 Rules-IQ Short** (`35s`) | *"ทำไมโปรไม่ใส่ `Field Engineers` (ฮีล 4) แต่เลือก `Quick Block` (กัน 3)?"* | Hidden information (`Quick Block` ruins opponent lethal math) vs open HP heal + Response lockout rule (`2–4` Responses max!). |
| 10 | **9:16 Timeline Mastery** (`40s`) | *"โกงเทิร์นแบบถูกกฎ! เทคนิคดัน `TL 10` ข้ามเฟส + บังคับคู่แข่งเดินก่อน"* | Alternating tie-break rule (*"most recent actor goes last"*) + `Cold Silence` / `TL 4` phase-skip trap. |
| 11 | **9:16 Scenario Strategy** (`45s`) | *"3 แผนที่แข่งจริง Challenger Cup: จุดตายที่ต้องรู้ก่อนลงโต๊ะ!"* | *Sleeping Leviathan* (`8 VP` flanks > `5 VP` center), *Lockdown* (Impassable bypass), *Shattered Vortex* (Instant Flip + Pulse 4 `6 dmg` wipe!). |
| 12 | **YouTube 16:9 Masterclass** (`10–12m`) | *"คัมภีร์จัดทีม & เด็คการ์ด Gundam Assemble ระดับแข่ง (3 ทีม 12 ตัว 36 การ์ดไม่ซ้ำ + วิธีตัด Sideboard 4→3)"* | Full walkthrough of the 3-Squad Vol. 1 Blueprint, 36-card zero-overlap list, 5-min sideboard matrix, and live Alphaside meta breakdown. |
