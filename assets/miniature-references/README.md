# Official Bandai *Gundam Assemble* Miniature & Accessory References

Local studio reference photos downloaded directly from official Bandai Hobby product pages (`1500x1500` JPEGs).
Use these images as visual grounding for `image-generator` prompts and visual accuracy verification.

> **Catalog Totals:** `24` Bandai Product Pages (`17` Unit Sets + `7` Tabletop Accessories) | `75` Local Images

## Re-Syncing / Adding Future Releases

Bandai Hobby CloudFront image URLs expire in ~200 seconds, so always keep local copies here and re-fetch via:

```powershell
# Download any missing sets or re-sync a specific set:
python scripts/fetch_miniature_references.py --set ST01 --force
```

---

## Unit Sets (17 Sets)

### `ST01` — GUNDAM ASSEMBLE STARTER SET 01 [ST01] ([Bandai `01_7197`](https://global.bandai-hobby.net/en-us/item/01_7197/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`ST01-box-cover-and-board.jpg`](./ST01/ST01-box-cover-and-board.jpg) | `box_contents` | `1500x1500` | ST01 box cover showing unit artwork and 6 painted miniatures on tabletop hex terrain with D10 dice. |
| [`ST01-U01-gundam-rx78-2.jpg`](./ST01/ST01-U01-gundam-rx78-2.jpg) | `individual_miniature` | `1500x1500` | RX-78-2 Gundam (ST01-U01) leaping off short black peg on black hex base; right hand open forward, left arm extended holding pink Beam Saber horizontally. |
| [`ST01-U02-wing-gundam-zero-ew.jpg`](./ST01/ST01-U02-wing-gundam-zero-ew.jpg) | `individual_miniature` | `1500x1500` | Wing Gundam Zero (EW) (ST01-U02) suspended on vertical black flight peg on black hex base; four feathered white wings swept back, aiming dark-gray Twin Buster Rifle two-handed forward-left. |
| [`ST01-U03-gundam-barbatos-lupus-rex.jpg`](./ST01/ST01-U03-gundam-barbatos-lupus-rex.jpg) | `individual_miniature` | `1500x1500` | Gundam Barbatos Lupus Rex (ST01-U03) crouching wide-stanced directly on black hex base; yellow-gold clawed hands, right arm reaching out, Tail Blade sweeping upward-right. |
| [`ST01-U04-chars-zaku-ii.jpg`](./ST01/ST01-U04-chars-zaku-ii.jpg) | `individual_miniature` | `1500x1500` | Char's Zaku II (ST01-U04) leaping mid-air on vertical black flight peg on black hex base; salmon-pink/crimson armor, commander fin, aiming dark-gray Zaku Bazooka over right shoulder with both hands. |
| [`ST01-U05-gundam-epyon-ew.jpg`](./ST01/ST01-U05-gundam-epyon-ew.jpg) | `individual_miniature` | `1500x1500` | Gundam Epyon (EW) (ST01-U05) poised on right toe tip on black hex base; crimson/navy armor, bat wings flared, raising bright translucent-green Beam Sword overhead with both hands and hip power cable. |
| [`ST01-U06-gundam-vidar.jpg`](./ST01/ST01-U06-gundam-vidar.jpg) | `individual_miniature` | `1500x1500` | Gundam Vidar (ST01-U06) leaping mid-air on vertical black flight peg on black hex base; sky-blue/black armor with red arm thruster, right arm raised aiming dark Handgun, left arm extended holding Burst Saber, side-skirt saber racks flaring. |
| [`ST01-group-unpainted.jpg`](./ST01/ST01-group-unpainted.jpg) | `unpainted_group` | `1500x1500` | Unpainted gray plastic CG renders on black hex bases (Barbatos Lupus Rex, Char's Zaku II, Gundam Vidar, Gundam Epyon EW, Wing Gundam Zero EW). |

### `DX01` — GUNDAM ASSEMBLE DELUXE SET 01 [DX01] ([Bandai `01_7198`](https://global.bandai-hobby.net/en-us/item/01_7198/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`DX01-box-cover.jpg`](./DX01/DX01-box-cover.jpg) | `box_contents` | `1500x1500` | DX01 box cover ('U.C.0079 DELUXE SET 01') depicting Battle of A Baoa Qu. |
| [`DX01-group-painted.jpg`](./DX01/DX01-group-painted.jpg) | `group_lineup` | `1500x1500` | All 13 painted DX01 miniatures on black hex bases: Musai, White Base, Oggo, Zaku I, GM, twin Ball, Zaku Minelayer, Rick Dom, Guncannon, Guntank, Zeong Head, Zeong, and dual-bazooka RX-78-2 Gundam. |
| [`DX01-group-unpainted.jpg`](./DX01/DX01-group-unpainted.jpg) | `unpainted_group` | `1500x1500` | All 13 DX01 miniatures in unpainted dark-gray CG sculpt renders on black hex bases. |

### `EX01` — GUNDAM ASSEMBLE EXPANSION PACK 01 [EX01] ([Bandai `01_7199`](https://global.bandai-hobby.net/en-us/item/01_7199/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX01-box-cover.jpg`](./EX01/EX01-box-cover.jpg) | `box_contents` | `1500x1500` | EX01 box cover featuring Torohachi, Unicorn Gundam (Destroy Mode), and Delta Plus. |
| [`EX01-U01-unicorn-gundam-destroy-mode.jpg`](./EX01/EX01-U01-unicorn-gundam-destroy-mode.jpg) | `individual_miniature` | `1500x1500` | Unicorn Gundam Destroy Mode (EX01-U01) on angled black heel peg on black hex base; white armor with exposed crimson Psycho-Frame, gold V-fin, swinging curved pink Beam Saber arc in right hand. |
| [`EX01-U02-torohachi.jpg`](./EX01/EX01-U02-torohachi.jpg) | `individual_miniature` | `1500x1500` | Torohachi TOLRO-800 (EX01-U02) on vertical black flight peg on black hex base; yellow-orange petite mobile suit with pale-blue canopy, white roll bars, twin open manipulator claws. |
| [`EX01-U03-delta-plus.jpg`](./EX01/EX01-U03-delta-plus.jpg) | `individual_miniature` | `1500x1500` | Delta Plus (EX01-U03) on angled rear black peg on black hex base; slate-blue/gray armor with royal-blue accents, shield angled across torso, long Beam Rifle extending forward-left. |
| [`EX01-group-unpainted.jpg`](./EX01/EX01-group-unpainted.jpg) | `unpainted_group` | `1500x1500` | Unpainted gray plastic CG renders on black hex bases for EX01 (Torohachi, Delta Plus, Unicorn Gundam Destroy Mode). |

### `EX02` — GUNDAM ASSEMBLE EXPANSION PACK 02 [EX02] ([Bandai `01_7200`](https://global.bandai-hobby.net/en-us/item/01_7200/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX02-box-cover.jpg`](./EX02/EX02-box-cover.jpg) | `box_contents` | `1500x1500` | EX02 box cover featuring Darilbalde, Gundam Aerial, and Gundam Pharact. |
| [`EX02-U01-gundam-aerial.jpg`](./EX02/EX02-U01-gundam-aerial.jpg) | `individual_miniature` | `1500x1500` | Gundam Aerial (EX02-U01) leaping forward-left off short black ankle peg on black hex base; white/blue/yellow/red armor with glowing Permet slits, Beam Rifle in right hand, full blue-white Escutcheon shield on left arm. |
| [`EX02-U02-gundam-pharact.jpg`](./EX02/EX02-U02-gundam-pharact.jpg) | `individual_miniature` | `1500x1500` | Gundam Pharact (EX02-U02) hovering off angled black foot peg on black hex base; dark charcoal-teal armor with orange vents and pale-gray clawed feet, shoulder flight binders flared, aiming long Beam Arquebus upward-right. |
| [`EX02-U03-darilbalde.jpg`](./EX02/EX02-U03-darilbalde.jpg) | `individual_miniature` | `1500x1500` | Darilbalde (EX02-U03) hovering off vertical leg peg on black hex base; crimson-red armor with dark torso and silver-gray clawed feet, dual shoulder shields flared, wielding double-ended green Beam Javelin across chest. |
| [`EX02-group-unpainted.jpg`](./EX02/EX02-group-unpainted.jpg) | `unpainted_group` | `1500x1500` | Unpainted gray plastic CG renders on black hex bases for EX02 (Gundam Pharact, Gundam Aerial, Darilbalde). |

### `PA01` — GUNDAM ASSEMBLE PAINT PACK 01 [PA01] ([Bandai `01_7201`](https://global.bandai-hobby.net/en-us/item/01_7201/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`PA01-box-contents-and-brush.jpg`](./PA01/PA01-box-contents-and-brush.jpg) | `box_contents` | `1500x1500` | PA01 box cover showing painted Guncannon, Guntank, RX-78-2, 4 Mr. Hobby paint jars, and paintbrush. |
| [`PA01-group-painted-and-paints.jpg`](./PA01/PA01-group-painted-and-paints.jpg) | `group_lineup` | `1500x1500` | Clean studio shot of all 3 painted PA01 miniatures (Guncannon, Guntank, RX-78-2) with 4 Acrysion Base paint jars and GSI Creos BS01 brush. |
| [`PA01-U01-gundam-rx78-2.jpg`](./PA01/PA01-U01-gundam-rx78-2.jpg) | `individual_miniature` | `1500x1500` | Gundam Elite Mobile Suit (PA01-U01) standing wide-stanced directly on black hex base; aiming gray Beam Rifle with yellow scope forward-left, tricolor shield on left forearm. |
| [`PA01-U02-guncannon.jpg`](./PA01/PA01-U02-guncannon.jpg) | `individual_miniature` | `1500x1500` | Guncannon In Position (PA01-U02) lying prone behind a sculpted brown rocky mound on black hex base; red/gray armor, green visor, twin shoulder cannons aimed forward. |
| [`PA01-U03-guntank.jpg`](./PA01/PA01-U03-guntank.jpg) | `individual_miniature` | `1500x1500` | Guntank Battlefield Bombarder (PA01-U03) mounted on black hex base; blue/red/gray hull on tank treads, twin long shoulder cannons angled up-left, quad-barrel forearm launchers. |
| [`PA01-group-unpainted.jpg`](./PA01/PA01-group-unpainted.jpg) | `unpainted_group` | `1500x1500` | Unpainted gray plastic CG renders on black hex bases for PA01 (Guncannon, Guntank, RX-78-2). |

### `EX03` — GUNDAM ASSEMBLE EXPANSION PACK 03 [EX03] ([Bandai `01_7202`](https://global.bandai-hobby.net/en-us/item/01_7202/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX03-box-cover.jpg`](./EX03/EX03-box-cover.jpg) | `box_contents` | `1500x1500` | EX03 box cover featuring Magella Top, Gouf, and Magella Attack. |
| [`EX03-magella-attack.jpg`](./EX03/EX03-magella-attack.jpg) | `individual_miniature` | `1500x1500` | Magella Attack (EX03-PREVIEW-U02) tank perched on sculpted brown earth ridge on black hex base; olive-green armor, yellow headlights, twin front machine guns, tall Magella Top cannon turret. |
| [`EX03-gouf.jpg`](./EX03/EX03-gouf.jpg) | `individual_miniature` | `1500x1500` | Gouf MS-07B (EX03-PREVIEW-U01) wide-stanced directly on black hex base; two-tone blue armor, commander horn, pink mono-eye, left 5-barrel finger vulcan + curved shield aimed forward, right arm whipping gray segmented Heat Rod. |
| [`EX03-magella-top.jpg`](./EX03/EX03-magella-top.jpg) | `individual_miniature` | `1500x1500` | Magella Top (EX03-PREVIEW-U03) pair of olive-green winged detachable flying turrets mounted on billowing dark smoke-plume sculpt on black hex base. |
| [`EX03-group-unpainted.jpg`](./EX03/EX03-group-unpainted.jpg) | `unpainted_group` | `1500x1500` | Unpainted gray plastic CG renders on black hex bases for EX03 (Magella Attack, Magella Top, Gouf). |

### `EX04` — GUNDAM ASSEMBLE EXPANSION PACK 04 [EX04] ([Bandai `01_7203`](https://global.bandai-hobby.net/en-us/item/01_7203/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX04-box-cover.jpg`](./EX04/EX04-box-cover.jpg) | `box_contents` | `1500x1500` | EX04 box cover featuring Gundam Deathscythe, Wing Gundam, and Gundam Heavyarms. |
| [`EX04-gundam-deathscythe.jpg`](./EX04/EX04-gundam-deathscythe.jpg) | `individual_miniature` | `1500x1500` | Gundam Deathscythe (EX04-PREVIEW-U02) wide-stanced directly on black hex base; dark-navy/white/gold armor, sweeping translucent-green Beam Scythe overhead with right arm, raising Buster Shield with green energy flare on left. |
| [`EX04-wing-gundam.jpg`](./EX04/EX04-wing-gundam.jpg) | `individual_miniature` | `1500x1500` | Wing Gundam TV ver. (EX04-PREVIEW-U01) hovering vertically on black leg peg on black hex base; tricolor armor, folded red-white bird wings, Buster Rifle held down-left in right hand, red-white shield on left arm. |
| [`EX04-gundam-heavyarms.jpg`](./EX04/EX04-gundam-heavyarms.jpg) | `individual_miniature` | `1500x1500` | Gundam Heavyarms (EX04-PREVIEW-U03) standing squarely on black hex base; orange-red/white/yellow armor with open chest gatling doors and shoulder/leg missile pods, multi-barrel Beam Gatling on left forearm. |
| [`EX04-group-unpainted.jpg`](./EX04/EX04-group-unpainted.jpg) | `unpainted_group` | `1500x1500` | Unpainted gray plastic CG renders on black hex bases for EX04 (Gundam Deathscythe, Gundam Heavyarms, Wing Gundam). |

### `DX02` — GUNDAM ASSEMBLE DELUXE SET 02 [DX02] ([Bandai `01_7204`](https://global.bandai-hobby.net/en-us/item/01_7204/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`DX02-box-cover.jpg`](./DX02/DX02-box-cover.jpg) | `box_contents` | `1500x1500` | DX02 box cover ('C.E.71 DELUXE SET 02') depicting Earth Alliance vs ZAFT. |
| [`DX02-group-painted.jpg`](./DX02/DX02-group-painted.jpg) | `group_lineup` | `1500x1500` | All 14 painted DX02 miniatures on black hex bases: LaGOWE, ZnO, Skygrasper, Archangel, CGUE, Sword Strike, Moebius Zero, Duel Assault Shroud, Buster, Strike Lone Guardian, Blitz, Aegis, Aile Strike, and Launcher Strike. |
| [`DX02-group-unpainted.jpg`](./DX02/DX02-group-unpainted.jpg) | `unpainted_group` | `1500x1500` | All 14 DX02 miniatures in unpainted dark-gray CG sculpt renders on black hex bases. |

### `EX05` — GUNDAM ASSEMBLE EXPANSION PACK 05 [EX05] ([Bandai `01_7205`](https://global.bandai-hobby.net/en-us/item/01_7205/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX05-box-cover.jpg`](./EX05/EX05-box-cover.jpg) | `box_contents` | `1500x1500` | EX05 box cover featuring purple Space Leo, Tallgeese, and olive-green Ground Leo. |
| [`EX05-leo-ground.jpg`](./EX05/EX05-leo-ground.jpg) | `individual_miniature` | `1500x1500` | Leo Ground Type (EX05-PREVIEW-U02) walking directly on black hex base; olive-green armor, yellow square visor, holding drum-fed 105mm Rifle across waist with both hands. |
| [`EX05-leo-space.jpg`](./EX05/EX05-leo-space.jpg) | `individual_miniature` | `1500x1500` | Leo Space Type (EX05-PREVIEW-U02) suspended on vertical black flight peg on black hex base; purple armor with dark-blue feet and twin backpack vernier pods, aiming large gray shoulder cannon forward-left. |
| [`EX05-tallgeese.jpg`](./EX05/EX05-tallgeese.jpg) | `individual_miniature` | `1500x1500` | Tallgeese (EX05-PREVIEW-U01) leaping off right toe on black hex base; white/dark-gray armor with red helmet crest, flared Super Vernier thrusters, Dober Gun held downward along right side, circular shield on left arm. |
| [`EX05-group-unpainted.jpg`](./EX05/EX05-group-unpainted.jpg) | `unpainted_group` | `1500x1500` | Unpainted gray plastic CG renders on black hex bases for EX05 (Space Leo, Ground Leo, Tallgeese with sculpted eagle emblem shield). |

### `EX06` — GUNDAM ASSEMBLE EXPANSION PACK 06 [EX06] ([Bandai `01_7327`](https://global.bandai-hobby.net/en-us/item/01_7327/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX06-group-painted.jpg`](./EX06/EX06-group-painted.jpg) | `group_lineup` | `1500x1500` | Painted CG lineup of EX06: Mighty Strike Freedom Gundam (left, Proud Defender gold/white wings, katana + beam saber) and Infinite Justice Gundam Type II (right, crimson-pink armor, X-wings, shield & beam saber). |
| [`EX06-contents-preview.jpg`](./EX06/EX06-contents-preview.jpg) | `box_contents` | `1500x1500` | EX06 product contents preview showing the 2 painted minis with placeholder box, cards, and tokens. |

### `EX07` — GUNDAM ASSEMBLE EXPANSION PACK 07 [EX07] ([Bandai `01_7328`](https://global.bandai-hobby.net/en-us/item/01_7328/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX07-group-painted.jpg`](./EX07/EX07-group-painted.jpg) | `group_lineup` | `1500x1500` | Painted CG lineup of EX07: GFReD (left, purple/green/orange), GQuuuuuuX Omega Psycommu (center, white/red/blue leaping with glowing yellow heat axe & shield), and Red Gundam (right, crimson with beam saber & Zeon-emblem shield). |
| [`EX07-contents-preview.jpg`](./EX07/EX07-contents-preview.jpg) | `box_contents` | `1500x1500` | EX07 product contents preview showing the 3 painted minis with placeholder box, cards, and tokens. |

### `EX08` — GUNDAM ASSEMBLE EXPANSION PACK 08 [EX08] ([Bandai `01_7329`](https://global.bandai-hobby.net/en-us/item/01_7329/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX08-group-painted.jpg`](./EX08/EX08-group-painted.jpg) | `group_lineup` | `1500x1500` | Painted lineup of EX08: Sazabi (left, dual-hex base, crimson), Nu Gundam (center, white/navy with Fin Funnel wing), and Axis asteroid rock with 4 glowing orange thrusters (right). |
| [`EX08-contents-preview.jpg`](./EX08/EX08-contents-preview.jpg) | `box_contents` | `1500x1500` | EX08 product contents preview showing Sazabi, Nu Gundam, and mystery token placeholder. |

### `SC01` — GUNDAM ASSEMBLE SCENARIO PACK 01 [SC01] ([Bandai `01_7330`](https://global.bandai-hobby.net/en-us/item/01_7330/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`SC01-group-painted.jpg`](./SC01/SC01-group-painted.jpg) | `group_lineup` | `1500x1500` | Painted lineup of SC01: 3 diorama Zaku II miniatures on black hex bases (kneeling green Bazooka Zaku II on debris ramp, Char's Zaku II with Machine Gun + terrain/buggy, green Zaku II swinging Heat Hawk over Guncannon wreckage). |
| [`SC01-contents-preview.jpg`](./SC01/SC01-contents-preview.jpg) | `box_contents` | `1500x1500` | SC01 product contents preview showing 3 painted minis with placeholder box, scenario sheets, cards, and tokens. |

### `EX09` — GUNDAM ASSEMBLE EXPANSION PACK 09 [EX09] ([Bandai `01_7331`](https://global.bandai-hobby.net/en-us/item/01_7331/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX09-group-painted.jpg`](./EX09/EX09-group-painted.jpg) | `group_lineup` | `1500x1500` | Painted lineup of EX09: twin blue RB-79 Balls on shared hex base (left), RX-78-2 Gundam with pink Beam Javelin (center), and mint-green GM leaping with Beam Spray Gun (right). |
| [`EX09-contents-preview.jpg`](./EX09/EX09-contents-preview.jpg) | `box_contents` | `1500x1500` | EX09 product contents preview showing 3 painted minis with placeholder box, cards, and tokens. |

### `DX03` — GUNDAM ASSEMBLE DELUXE SET 03 [DX03] ([Bandai `01_7332`](https://global.bandai-hobby.net/en-us/item/01_7332/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`DX03-group-painted.jpg`](./DX03/DX03-group-painted.jpg) | `group_lineup` | `1500x1500` | All 16 painted DX03 G Gundam miniatures on black hex bases: Dragon, Rose, Burning/God, Maxter, Bolt; 4x Death Army + Master Gundam; 2x Gundam Heads, Dark Gundam forms, and giant Dark Gundam boss on multi-hex base. |

### `EX10` — GUNDAM ASSEMBLE EXPANSION PACK 10 [EX10] Mobile Suit Z Gundam ([Bandai `01_7526`](https://bandai-hobby.net/item/01_7526/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX10-group-painted.jpg`](./EX10/EX10-group-painted.jpg) | `group_lineup` | `1500x1500` | Painted lineup of EX10 (Z Gundam): Zeta Gundam with Hyper Mega Launcher + pink beam, Waverider Zeta on plume base, metallic gold Hyaku-Shiki, and emerald-green/navy Nemo. |
| [`EX10-contents-preview.jpg`](./EX10/EX10-contents-preview.jpg) | `box_contents` | `1500x1500` | EX10 product contents preview showing 4 painted minis with placeholder box, cards, and tokens. |

### `EX11` — GUNDAM ASSEMBLE EXPANSION PACK 11 [EX11] Mobile Suit Gundam RG XARX-ZERO ([Bandai `01_7527`](https://bandai-hobby.net/item/01_7527/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`EX11-group-painted.jpg`](./EX11/EX11-group-painted.jpg) | `group_lineup` | `1500x1500` | Painted lineup of EX11: unrevealed mystery unit silhouette ('? Apocalypse NOW DESIGNNING'), Gundam RG XARX-ZERO leaping off pillar base wielding twin pink slash blades, and orange winged drone/MA. |
| [`EX11-contents-preview.jpg`](./EX11/EX11-contents-preview.jpg) | `box_contents` | `1500x1500` | EX11 product contents preview with placeholder box, cards, and tokens. |

---

## Official Tabletop Accessories (7 Sets)

### `GM01` — GUNDAM ASSEMBLE OFFICIAL GAME MAP 01 [GM01] Ground Area ([Bandai `01_7520`](https://bandai-hobby.net/item/01_7520/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`GM01-ground-map-and-timeline.jpg`](./accessories/GM01/GM01-ground-map-and-timeline.jpg) | `accessory` | `1500x1500` | Official Game Map 01 Ground Area (13x12 sandy-brown ground hex grid with white borders) and neutral gray/red-blue Timeline & VP mat. |
| [`GM01-tabletop-setup-example.jpg`](./accessories/GM01/GM01-tabletop-setup-example.jpg) | `accessory` | `1500x1500` | Full tabletop setup showing ST01 minis fighting on GM01 Ground Area mat with TE01 rocky terrain risers, unit cards, and timeline strip. |

### `GM02` — GUNDAM ASSEMBLE OFFICIAL GAME MAP 02 [GM02] Space Area ([Bandai `01_7521`](https://bandai-hobby.net/item/01_7521/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`GM02-space-map-and-timeline.jpg`](./accessories/GM02/GM02-space-map-and-timeline.jpg) | `accessory` | `1500x1500` | Official Game Map 02 Space Area (deep cosmic blue-indigo space hex grid) and neutral gray/red-blue Timeline & VP mat. |
| [`GM02-tabletop-setup-example.jpg`](./accessories/GM02/GM02-tabletop-setup-example.jpg) | `accessory` | `1500x1500` | Full tabletop setup showing DX01 minis fighting on GM02 Space Area mat with space hex risers, unit cards, and timeline strip. |

### `TL01` — GUNDAM ASSEMBLE OFFICIAL TIMELINE 01 [TL01] Mobile Suit Gundam ([Bandai `01_7522`](https://bandai-hobby.net/item/01_7522/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`TL01-msg-timeline-mat.jpg`](./accessories/TL01/TL01-msg-timeline-mat.jpg) | `accessory` | `1500x1500` | Official Timeline 01 Mobile Suit Gundam mat featuring Amuro Ray & Lalah Sune Newtype space art with Red/Blue 1-10 Timeline track and VP zones. |
| [`TL01-tabletop-setup-example.jpg`](./accessories/TL01/TL01-tabletop-setup-example.jpg) | `accessory` | `1500x1500` | Tabletop setup showing ST01 match alongside TL01 MSG Timeline mat. |

### `TL02` — GUNDAM ASSEMBLE OFFICIAL TIMELINE 02 [TL02] Mobile Suit Gundam SEED ([Bandai `01_7523`](https://bandai-hobby.net/item/01_7523/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`TL02-seed-timeline-mat.jpg`](./accessories/TL02/TL02-seed-timeline-mat.jpg) | `accessory` | `1500x1500` | Official Timeline 02 Mobile Suit Gundam SEED mat featuring Kira, Athrun, Lacus, and Archangel/ZAFT scene art with Red/Blue 1-10 Timeline track. |
| [`TL02-tabletop-setup-example.jpg`](./accessories/TL02/TL02-tabletop-setup-example.jpg) | `accessory` | `1500x1500` | Tabletop setup showing Sword Strike & ST01 minis alongside TL02 SEED Timeline mat. |

### `TO01` — GUNDAM ASSEMBLE OFFICIAL TOKEN 01 [TO01] Damage & Energy ([Bandai `01_7524`](https://bandai-hobby.net/item/01_7524/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`TO01-damage-and-energy-tokens.jpg`](./accessories/TO01/TO01-damage-and-energy-tokens.jpg) | `accessory` | `1500x1500` | Official acrylic Damage tokens (orange 1, crimson 5, dark maroon 10 octagons with impact cracks) and yellow triangular Lightning Energy tokens. |
| [`TO01-tokens-on-unit-card.jpg`](./accessories/TO01/TO01-tokens-on-unit-card.jpg) | `accessory` | `1500x1500` | Close-up of TO01 Damage (1, 5, 10) and Energy tokens placed on ST01-U01 RX-78-2 Gundam's Unit Card. |

### `TO02` — GUNDAM ASSEMBLE OFFICIAL TOKEN 02 [TO02] Victory Point ([Bandai `01_7525`](https://bandai-hobby.net/item/01_7525/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`TO02-victory-point-tokens.jpg`](./accessories/TO02/TO02-victory-point-tokens.jpg) | `accessory` | `1500x1500` | Official beveled black-and-silver/gold acrylic Victory Point tokens (1, 2, 5, 10 VP). |
| [`TO02-tokens-on-timeline-mat.jpg`](./accessories/TO02/TO02-tokens-on-timeline-mat.jpg) | `accessory` | `1500x1500` | Close-up of TO02 VP tokens placed in the Blue Side Victory Points zone of a Timeline mat. |

### `TE01` — GUNDAM ASSEMBLE TERRAIN PACK 01 [TE01] Rocky Area ([Bandai `01_7528`](https://bandai-hobby.net/item/01_7528/))

| File | Type | Dimensions | Visual Description |
| :--- | :--- | :---: | :--- |
| [`TE01-rocky-terrain-painted.jpg`](./accessories/TE01/TE01-rocky-terrain-painted.jpg) | `accessory` | `1500x1500` | Painted 3D plastic Terrain Pack 01 Rocky Area modular multi-hex elevated rock pillars/cliffs topped with black hex sockets. |
| [`TE01-rocky-terrain-unpainted.jpg`](./accessories/TE01/TE01-rocky-terrain-unpainted.jpg) | `accessory` | `1500x1500` | Unpainted gray CG render of all TE01 Rocky Area plastic terrain pieces. |
| [`TE01-tabletop-setup-with-st01.jpg`](./accessories/TE01/TE01-tabletop-setup-with-st01.jpg) | `accessory` | `1500x1500` | High-detail tabletop diorama showing all 6 ST01 minis battling across elevated painted TE01 Rocky Area terrain on GM01 Ground Area map. |
