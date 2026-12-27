# Gundam Assemble — Statistical Analysis Summary (Monte Carlo Engine)

- **Source:** `database/master_database.json` (version `2026-12-13`)
- **Rules:** D10 (`4+` Hit = 70%, `9–10` Crit = 20%; Zero System `7–10` = 40%; Crit die IS a Hit die)
- **Simulation:** `n = 100,000` trials per attack, deterministic seed `20261226`
- **Analytical Sanity Checks:** `ALL PASSED`

## 1. Closed-Form Math Sanity Checks

| Metric | Exact | Simulated | Abs Diff | Pass |
| :--- | :---: | :---: | :---: | :---: |
| ST01-U01 Vulcan Str 3 P(Crit >= 1) | `0.4880` | `0.4874` | `0.0006` | `PASS` |
| ST01-U01 Vulcan Str 3 ED | `2.7832` | `2.7861` | `0.0029` | `PASS` |
| ST01-U01 Beam Saber Str 6 ED | `5.6757` | `5.6717` | `0.0040` | `PASS` |
| ST01-U02 Twin Buster 6d Control P(Crit >= 1) [9+] | `0.7379` | `0.7388` | `0.0009` | `PASS` |
| ST01-U02 Twin Buster 6d Zero System P(Crit >= 1) [7+] | `0.9533` | `0.9525` | `0.0008` | `PASS` |

## 2. ST01 6-Unit Efficiency Table (Base Kit, No Cards)

| ID | Unit | VP | HP | Start TL | HP/VP | Best Base Weapon | ED | ED/TL | ED vs 1-Shield | P(Kill 12 HP) | CV |
| :--- | :--- | :-: | :-: | :-: | :-: | :--- | :-: | :-: | :-: | :-: | :-: |
| `ST01-U01` | Gundam | 8 | 15 | 2 | **`1.875`** | Beam Saber (`3 TL`) | `5.67` | **`1.89`** | `4.67` | `0.0%` | `0.28` |
| `ST01-U02` | Wing Gundam Zero (EW) | 9 | 12 | 3 | **`1.333`** | Twin Buster Rifle (`4 TL`) | `6.55` | **`1.64`** | `5.55` | `0.0%` | `0.30` |
| `ST01-U03` | Gundam Barbatos Lupus Rex | 10 | 17 | 2 | **`1.700`** | Tail Blade (`4 TL`) | `5.70` | **`1.42`** | `4.70` | `0.0%` | `0.24` |
| `ST01-U04` | Char's Zaku II | 7 | 12 | 2 | **`1.714`** | Zaku Bazooka (`4 TL`) | `6.48` | **`1.62`** | `5.48` | `0.0%` | `0.25` |
| `ST01-U05` | Gundam Epyon (EW) | 9 | 15 | 3 | **`1.667`** | Beam Sword (`3 TL`) | `5.69` | **`1.90`** | `4.69` | `0.0%` | `0.24` |
| `ST01-U06` | Gundam Vidar | 7 | 13 | 1 | **`1.857`** | Burst Saber (`4 TL`) | `7.26` | **`1.82`** | `6.26` | `0.0%` | `0.22` |

## 3. Named ST01 Key Combo / Buff Scenarios

### `ST01-U01` Gundam

| Scenario | Dice | TL | ED | ED/TL | ED vs 1-Sh | P(Crit 1+) | P(Kill 12) | P(Kill 15) | SD | CV |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Vulcan Guns (Base 3d) | 3 | 2 | **`2.79`** | `1.39` | `1.81` | `48.7%` | `0.0%` | `0.0%` | `1.29` | `0.46` |
| Beam Saber (Base 6d) | 6 | 3 | **`5.67`** | `1.89` | `4.67` | `73.6%` | `0.0%` | `0.0%` | `1.58` | `0.28` |
| Beam Saber + Frenzied Charge (2 Garrisons = 8d) | 8 | 3 | **`7.26`** | `2.42` | `6.26` | `83.0%` | `0.0%` | `0.0%` | `1.63` | `0.22` |
| Beam Saber + Limiter Release (1 Card = 9d) | 9 | 3 | **`8.03`** | `2.68` | `7.03` | `86.5%` | `0.0%` | `0.0%` | `1.65` | `0.21` |
| Epic Shot (0 Allies = 7d) | 7 | 3 | **`6.48`** | `2.16` | `5.48` | `79.0%` | `0.0%` | `0.0%` | `1.60` | `0.25` |
| Epic Shot (1 Ally = 9d) | 9 | 3 | **`8.02`** | `2.67` | `7.02` | `86.5%` | `0.0%` | `0.0%` | `1.65` | `0.21` |
| Epic Shot (2 Allies = 11d) | 11 | 3 | **`9.53`** | `3.18` | `8.53` | `91.5%` | `11.0%` | `0.0%` | `1.70` | `0.18` |
| Epic Shot (2 Allies + 1 Str Upgrade = 12d) | 12 | 3 | **`10.27`** | `3.42` | `9.27` | `93.1%` | `24.5%` | `0.0%` | `1.74` | `0.17` |
| Epic Shot (2 Allies + 2 Str Upgrades = 13d) | 13 | 3 | **`10.99`** | `3.66` | `9.99` | `94.5%` | `41.1%` | `1.0%` | `1.78` | `0.16` |
| Epic Shot (1 Ally = 9d) + Fracture (+3) | 9 | 3 | **`11.03`** | `3.68` | `10.00` | `86.7%` | `42.7%` | `0.0%` | `1.68` | `0.15` |
| Epic Shot (2 Allies = 11d) + Fracture (+3) | 11 | 3 | **`12.53`** | `4.18` | `11.53` | `91.3%` | `75.2%` | `11.1%` | `1.71` | `0.14` |
| Epic Shot (2 Allies + 1 Str Upgrade = 12d) + Fracture (+3) | 12 | 3 | **`13.26`** | `4.42` | `12.26` | `93.1%` | `85.3%` | `24.4%` | `1.74` | `0.13` |

### `ST01-U02` Wing Gundam Zero (EW)

| Scenario | Dice | TL | ED | ED/TL | ED vs 1-Sh | P(Crit 1+) | P(Kill 12) | P(Kill 15) | SD | CV |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Beam Saber (Base 4d, Zero System 7+) | 4 | 2 | **`2.80`** | `1.40` | `1.81` | `87.0%` | `0.0%` | `0.0%` | `0.92` | `0.33` |
| Twin Buster Rifle (Base 6d, Zero System 7+) | 6 | 4 | **`6.55`** | `1.64` | `5.55` | `95.2%` | `0.0%` | `0.0%` | `1.95` | `0.30` |
| Twin Buster Rifle + Full Power (9d, Zero System) | 9 | 4 | **`9.51`** | `2.38` | `8.51` | `99.0%` | `16.0%` | `0.0%` | `2.03` | `0.21` |
| Twin Buster Rifle + Full Power + Limiter (12d, Zero) | 12 | 4 | **`12.06`** | `3.02` | `11.06` | `99.8%` | `66.0%` | `8.1%` | `1.97` | `0.16` |
| Twin Buster Rifle (No Zero System Control: 6d, 9+) | 6 | 4 | **`5.40`** | `1.35` | `4.40` | `73.9%` | `0.0%` | `0.0%` | `1.71` | `0.32` |

### `ST01-U03` Gundam Barbatos Lupus Rex

| Scenario | Dice | TL | ED | ED/TL | ED vs 1-Sh | P(Crit 1+) | P(Kill 12) | P(Kill 15) | SD | CV |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Rex Claws (Base 3d) | 3 | 2 | **`2.10`** | `1.05` | `1.13` | `48.8%` | `0.0%` | `0.0%` | `0.79` | `0.38` |
| Tail Blade (Base 7d) | 7 | 4 | **`5.69`** | `1.42` | `4.69` | `79.1%` | `0.0%` | `0.0%` | `1.36` | `0.24` |
| Tail Blade + Fight to the End (9d) | 9 | 4 | **`7.16`** | `1.79` | `6.16` | `86.5%` | `0.0%` | `0.0%` | `1.48` | `0.21` |
| Tail Blade + Annihilate TL0 Rex Claws (7d+3d) | 7 | 4 | **`7.79`** | `1.95` | `5.81` | `78.8%` | `0.0%` | `0.0%` | `1.58` | `0.20` |

### `ST01-U04` Char's Zaku II

| Scenario | Dice | TL | ED | ED/TL | ED vs 1-Sh | P(Crit 1+) | P(Kill 12) | P(Kill 15) | SD | CV |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Heat Hawk (Base 4d) | 4 | 2 | **`2.80`** | `1.40` | `1.81` | `59.1%` | `0.0%` | `0.0%` | `0.92` | `0.33` |
| Zaku Bazooka (Base 7d) | 7 | 4 | **`6.48`** | `1.62` | `5.48` | `79.1%` | `0.0%` | `0.0%` | `1.60` | `0.25` |
| Zaku Bazooka + Checkmate (Acc+2 -> 2+, 7d) | 7 | 4 | **`7.89`** | `1.97` | `6.89` | `79.1%` | `0.0%` | `0.0%` | `1.20` | `0.15` |
| Zaku Bazooka + Checkmate + Char Kick (+1 auto) | 7 | 4 | **`8.88`** | `2.22` | `7.88` | `79.0%` | `0.0%` | `0.0%` | `1.20` | `0.14` |

### `ST01-U05` Gundam Epyon (EW)

| Scenario | Dice | TL | ED | ED/TL | ED vs 1-Sh | P(Crit 1+) | P(Kill 12) | P(Kill 15) | SD | CV |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Heat Rod (Base 3d) | 3 | 2 | **`2.10`** | `1.05` | `1.13` | `48.8%` | `0.0%` | `0.0%` | `0.79` | `0.38` |
| Beam Sword (Base 7d, TL3) | 7 | 3 | **`5.69`** | `1.90` | `4.69` | `79.2%` | `0.0%` | `0.0%` | `1.36` | `0.24` |
| Beam Sword + Exploit Weakness (9d, TL3) | 9 | 3 | **`7.16`** | `2.39` | `6.16` | `86.6%` | `0.0%` | `0.0%` | `1.48` | `0.21` |
| War Edge ST01-T11 (Base 8d, TL3) | 8 | 3 | **`6.43`** | `2.14` | `5.43` | `83.2%` | `0.0%` | `0.0%` | `1.42` | `0.22` |
| War Edge + Exploit Weakness (10d, TL3) | 10 | 3 | **`7.90`** | `2.63` | `6.90` | `89.2%` | `0.0%` | `0.0%` | `1.54` | `0.20` |

### `ST01-U06` Gundam Vidar

| Scenario | Dice | TL | ED | ED/TL | ED vs 1-Sh | P(Crit 1+) | P(Kill 12) | P(Kill 15) | SD | CV |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Handguns (3d + TL0 Repeat 3d on dmg, TL3) | 3 | 3 | **`4.14`** | `1.38` | `2.22` | `48.8%` | `0.0%` | `0.0%` | `1.26` | `0.30` |
| Burst Saber (Base 8d, TL4) | 8 | 4 | **`7.27`** | `1.82` | `6.27` | `83.2%` | `0.0%` | `0.0%` | `1.62` | `0.22` |
| Burst Saber + AV Type-E (9d, TL4) | 9 | 4 | **`8.03`** | `2.01` | `7.03` | `86.6%` | `0.0%` | `0.0%` | `1.65` | `0.21` |

## 4. Legal ST01 3-Unit Squads (`<= 25 VP`, Ranked by Sum Best Base `ED/TL`)

| Rank | Squad (`<= 25 VP`) | Total VP | Total HP | HP/VP | Avg Start TL | Sum Best ED | Sum Best ED/TL |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | `ST01-U01 + ST01-U05 + ST01-U06` | 24 | 43 | `1.792` | `2.00` | `18.62` | **`5.60`** |
| 2 | `ST01-U01 + ST01-U04 + ST01-U05` | 24 | 42 | `1.750` | `2.33` | `17.84` | **`5.41`** |
| 3 | `ST01-U02 + ST01-U05 + ST01-U06` | 25 | 40 | `1.600` | `2.33` | `19.50` | **`5.35`** |
| 4 | `ST01-U01 + ST01-U02 + ST01-U06` | 24 | 40 | `1.667` | `2.00` | `19.49` | **`5.34`** |
| 5 | `ST01-U04 + ST01-U05 + ST01-U06` | 23 | 40 | `1.739` | `2.00` | `19.43` | **`5.33`** |
| 6 | `ST01-U01 + ST01-U04 + ST01-U06` | 22 | 40 | `1.818` | `1.67` | `19.41` | **`5.33`** |
| 7 | `ST01-U02 + ST01-U04 + ST01-U05` | 25 | 39 | `1.560` | `2.67` | `18.72` | **`5.15`** |
| 8 | `ST01-U01 + ST01-U02 + ST01-U04` | 24 | 39 | `1.625` | `2.33` | `18.70` | **`5.15`** |
| 9 | `ST01-U01 + ST01-U03 + ST01-U06` | 25 | 45 | `1.800` | `1.67` | `18.63` | **`5.13`** |
| 10 | `ST01-U02 + ST01-U04 + ST01-U06` | 23 | 37 | `1.609` | `2.00` | `20.29` | **`5.07`** |
| 11 | `ST01-U01 + ST01-U03 + ST01-U04` | 25 | 44 | `1.760` | `2.00` | `17.85` | **`4.93`** |
| 12 | `ST01-U03 + ST01-U04 + ST01-U06` | 24 | 42 | `1.750` | `1.67` | `19.44` | **`4.86`** |

## 5. Top 10 Cross-Set Verified Squads (`<= 25 VP`, Ranked by Sum Best Base `ED/TL`)

| Rank | Squad (`<= 25 VP`) | Total VP | Total HP | Avg Start TL | Sum Best ED/TL |
| :-: | :--- | :-: | :-: | :-: | :-: |
| 1 | Gundam + Gundam Vidar + Gundam Aerial (`ST01-U01/ST01-U06/EX02-U01`) | 25 | 44 | `1.33` | **`5.78`** |
| 2 | Gundam + Gundam Epyon + Gundam Vidar (`ST01-U01/ST01-U05/ST01-U06`) | 24 | 43 | `2.00` | **`5.60`** |
| 3 | Gundam + Zaku I + Musai (`ST01-U01/DX01-U07/DX01-U12`) | 25 | 44 | `2.67` | **`5.59`** |
| 4 | Gundam + Char's Zaku II + Gundam Aerial (`ST01-U01/ST01-U04/EX02-U01`) | 25 | 43 | `1.67` | **`5.58`** |
| 5 | Gundam Vidar + Rick Dom + Musai (`ST01-U06/DX01-U08/DX01-U12`) | 25 | 45 | `3.00` | **`5.55`** |
| 6 | Gundam Vidar + GM + Musai (`ST01-U06/DX01-U04/DX01-U12`) | 25 | 43 | `2.33` | **`5.53`** |
| 7 | Gundam Vidar + Gundam Aerial + Darilbalde (`ST01-U06/EX02-U01/EX02-U03`) | 25 | 42 | `1.67` | **`5.52`** |
| 8 | Gundam Vidar + Zaku I + Musai (`ST01-U06/DX01-U07/DX01-U12`) | 24 | 42 | `2.33` | **`5.52`** |
| 9 | Char's Zaku II + Gundam Vidar + Gundam Aerial (`ST01-U04/ST01-U06/EX02-U01`) | 24 | 41 | `1.33` | **`5.51`** |
| 10 | Gundam + Torohachi + Musai (`ST01-U01/EX01-U02/DX01-U12`) | 25 | 43 | `2.67` | **`5.50`** |
