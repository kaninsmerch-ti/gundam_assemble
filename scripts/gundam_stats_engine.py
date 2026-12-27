"""
Gundam Assemble — Statistical Analysis & Monte Carlo Engine
===========================================================
Deterministic D10 combat simulator & 25 VP squad combinatorics engine
built strictly from `database/master_database.json` and official rules:
- Hit: D10 >= 4 (70%; `Accuracy +A` shifts target to max(2, 4 - A))
- Crit: D10 >= 9 (20%; Zero System shifts target to 7+ = 40%)
- A Critical die IS ALSO a Hit die (NO double-counting).

Outputs (under `database/analytics/`):
- `unit_stats_report.json`   Full metrics, distributions, named ST01 combos, math sanity checks
- `unit_stats_summary.csv`   Flat per-unit comparison table for spreadsheets / YouTube descriptions
- `st01_25vp_squads.json`    All legal 3-unit squads (<= 25 VP) for ST01 + top cross-set verified squads
- `ANALYTICS_SUMMARY.md`     Human-readable Thai/English summary report

Zero external dependencies (Python 3.12 standard library only).
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import random
import re
from collections import Counter
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parents[1]
DB_PATH = ROOT_DIR / "database" / "master_database.json"
OUT_DIR = ROOT_DIR / "database" / "analytics"
DEFAULT_SEED = 20261226
DEFAULT_TRIALS = 100_000


def parse_weapon_mechanics(effects: str, unit_id: str) -> dict[str, Any]:
    """Parse D10 hit/crit modifiers from verbatim Bandai weapon effect text."""
    text = effects or ""
    acc_match = re.search(r"Accuracy\s*\+(\d+)", text, re.IGNORECASE)
    accuracy_bonus = int(acc_match.group(1)) if acc_match else 0

    crit_target = 7 if unit_id.startswith("ST01-U02") else 9
    flat_crit_dmg = 0
    per_crit_dmg_cap = 0
    crit_extra_dice = 0
    repeat_on_dmg = False

    if re.search(r"Critical:\s*\[?Damage\s*\+1\s+for\s+each\s+Critical\s+rolled", text, re.IGNORECASE):
        cap_match = re.search(r"max\.?\s*\+(\d+)", text, re.IGNORECASE)
        per_crit_dmg_cap = int(cap_match.group(1)) if cap_match else 4
    else:
        flat_match = re.search(r"Critical[^.]*\[?Damage\s*\+(\d+)\]?", text, re.IGNORECASE)
        if flat_match:
            flat_crit_dmg = int(flat_match.group(1))

    if re.search(r"Critical:\s*Roll\s+(\d+)\s+additional\s+dice", text, re.IGNORECASE):
        extra_match = re.search(r"Critical:\s*Roll\s+(\d+)\s+additional\s+dice", text, re.IGNORECASE)
        crit_extra_dice = int(extra_match.group(1))

    if re.search(r"Repeat\s+this\s+attack\s+at\s+Timeline\s+0", text, re.IGNORECASE):
        repeat_on_dmg = True

    return {
        "accuracy_bonus": accuracy_bonus,
        "hit_target": max(2, 4 - accuracy_bonus),
        "crit_target": crit_target,
        "flat_crit_dmg": flat_crit_dmg,
        "per_crit_dmg_cap": per_crit_dmg_cap,
        "crit_extra_dice": crit_extra_dice,
        "repeat_on_dmg": repeat_on_dmg,
    }


def simulate_attack_roll(
    rng: random.Random,
    strength: int,
    hit_target: int = 4,
    crit_target: int = 9,
    flat_crit_dmg: int = 0,
    per_crit_dmg_cap: int = 0,
    crit_extra_dice: int = 0,
) -> tuple[int, bool]:
    """Simulate a single D10 attack roll. Returns (total_damage, had_crit)."""
    hits = 0
    crits = 0
    for _ in range(strength):
        r = rng.randint(1, 10)
        if r >= hit_target:
            hits += 1
            if r >= crit_target:
                crits += 1
    had_crit = crits >= 1
    dmg = hits
    if had_crit:
        if flat_crit_dmg:
            dmg += flat_crit_dmg
        if per_crit_dmg_cap:
            dmg += min(crits, per_crit_dmg_cap)
        if crit_extra_dice:
            # Bonus dice roll for hits (no infinite re-trigger)
            for _ in range(crit_extra_dice):
                if rng.randint(1, 10) >= hit_target:
                    dmg += 1
    return dmg, had_crit


def run_attack_simulation(
    *,
    label: str,
    strength: int,
    tl_cost: int,
    hit_target: int = 4,
    crit_target: int = 9,
    flat_crit_dmg: int = 0,
    per_crit_dmg_cap: int = 0,
    crit_extra_dice: int = 0,
    repeat_on_dmg: bool = False,
    followup_attack: dict[str, Any] | None = None,
    auto_bonus_dmg: int = 0,
    fractured: bool = False,
    trials: int = DEFAULT_TRIALS,
    seed: int = DEFAULT_SEED,
    notes: str = "",
) -> dict[str, Any]:
    """Run deterministic Monte Carlo simulation for one weapon or combo scenario."""
    rng = random.Random(seed)
    total_dmg_list: list[int] = []
    dist: Counter[int] = Counter()
    crit_count = 0
    shield1_total = 0
    kill12_vs_1shield_count = 0
    sum_dmg = 0
    sum_sq = 0

    for _ in range(trials):
        dmg, had_crit = simulate_attack_roll(
            rng,
            strength=strength,
            hit_target=hit_target,
            crit_target=crit_target,
            flat_crit_dmg=flat_crit_dmg,
            per_crit_dmg_cap=per_crit_dmg_cap,
            crit_extra_dice=crit_extra_dice,
        )
        if had_crit:
            crit_count += 1
        dmg_no_auto = dmg
        if repeat_on_dmg and dmg > 0:
            dmg2, _ = simulate_attack_roll(
                rng,
                strength=strength,
                hit_target=hit_target,
                crit_target=crit_target,
                flat_crit_dmg=flat_crit_dmg,
                per_crit_dmg_cap=per_crit_dmg_cap,
                crit_extra_dice=crit_extra_dice,
            )
            # Shield -1 applies to each separate attack
            s1 = max(0, dmg_no_auto - 1) + max(0, dmg2 - 1)
            total = dmg + dmg2 + auto_bonus_dmg
            d1 = max(0, s1 + auto_bonus_dmg)
        elif followup_attack is not None:
            dmg2, _ = simulate_attack_roll(rng, **followup_attack)
            s1 = max(0, dmg_no_auto - 1) + max(0, dmg2 - 1)
            total = dmg + dmg2 + auto_bonus_dmg
            d1 = max(0, s1 + auto_bonus_dmg)
        else:
            # Official Bandai order: Shields reduce combat damage first, then Fracture adds +3 if remaining >= 3
            frac0 = 3 if (fractured and dmg_no_auto >= 3) else 0
            total = dmg_no_auto + frac0 + auto_bonus_dmg
            d1_base = max(0, dmg_no_auto - 1)
            frac1 = 3 if (fractured and d1_base >= 3) else 0
            d1 = d1_base + frac1 + auto_bonus_dmg

        shield1_total += d1
        if d1 >= 12:
            kill12_vs_1shield_count += 1
        dist[total] += 1
        sum_dmg += total
        sum_sq += total * total
        total_dmg_list.append(total)

    ed = sum_dmg / trials
    var = max(0.0, (sum_sq / trials) - ed * ed)
    sd = math.sqrt(var)
    cv = (sd / ed) if ed > 0 else 0.0
    ed_per_tl = (ed / tl_cost) if tl_cost > 0 else ed
    ed_vs_1shield = shield1_total / trials

    # Exact baseline hit-only EV (single roll, ignoring repeat bonus) for crit dependency context
    p_hit = (11 - hit_target) / 10.0
    base_hit_ev = strength * p_hit + (auto_bonus_dmg if not (repeat_on_dmg or followup_attack) else 0)
    if repeat_on_dmg:
        # Rough non-crit repeat EV (hit only)
        p_nonzero = 1.0 - (1.0 - p_hit) ** strength
        base_hit_ev = strength * p_hit * (1.0 + p_nonzero) + auto_bonus_dmg
    elif followup_attack is not None:
        p_hit_f = (11 - followup_attack.get("hit_target", 4)) / 10.0
        base_hit_ev += followup_attack["strength"] * p_hit_f + auto_bonus_dmg

    p_crit = crit_count / trials
    p_dmg_ge_5 = sum(c for d, c in dist.items() if d >= 5) / trials
    p_dmg_ge_8 = sum(c for d, c in dist.items() if d >= 8) / trials
    p_kill_12 = sum(c for d, c in dist.items() if d >= 12) / trials
    p_kill_15 = sum(c for d, c in dist.items() if d >= 15) / trials

    # Median & P90
    sorted_vals = sorted(dist.items())
    cumulative = 0
    median = 0
    p90 = 0
    got_med = False
    for dmg_val, count in sorted_vals:
        cumulative += count
        if not got_med and cumulative >= trials * 0.5:
            median = dmg_val
            got_med = True
        if cumulative >= trials * 0.9:
            p90 = dmg_val
            break

    return {
        "label": label,
        "strength": strength,
        "tl_cost": tl_cost,
        "hit_target": hit_target,
        "crit_target": crit_target,
        "flat_crit_dmg": flat_crit_dmg,
        "per_crit_dmg_cap": per_crit_dmg_cap,
        "crit_extra_dice": crit_extra_dice,
        "repeat_on_dmg": repeat_on_dmg,
        "auto_bonus_dmg": auto_bonus_dmg,
        "trials": trials,
        "expected_damage": round(ed, 4),
        "ed_per_tl": round(ed_per_tl, 4),
        "ed_vs_1shield": round(ed_vs_1shield, 4),
        "hit_only_ev": round(base_hit_ev, 4),
        "crit_bonus_ev": round(ed - base_hit_ev, 4),
        "std_dev": round(sd, 4),
        "cv": round(cv, 4),
        "median": median,
        "p90": p90,
        "p_crit_at_least_1": round(p_crit, 4),
        "p_dmg_ge_5": round(p_dmg_ge_5, 4),
        "p_dmg_ge_8": round(p_dmg_ge_8, 4),
        "p_kill_12hp": round(p_kill_12, 4),
        "p_kill_12hp_vs_1shield": round(kill12_vs_1shield_count / trials, 4),
        "p_kill_15hp": round(p_kill_15, 4),
        "dist": {str(k): round(v / trials, 5) for k, v in sorted_vals},
        "notes": notes,
    }


def build_named_st01_scenarios(trials: int, seed: int) -> dict[str, list[dict[str, Any]]]:
    """Model key named ST01 weapon/ability/card combos verbatim from database & cards."""
    scenarios: dict[str, list[tuple[str, dict[str, Any]]]] = {
        "ST01-U01": [
            ("Vulcan Guns (Base 3d)", dict(strength=3, tl_cost=2, crit_extra_dice=2, notes="Base TL2 Rng2")),
            ("Beam Saber (Base 6d)", dict(strength=6, tl_cost=3, flat_crit_dmg=2, notes="Base TL3 Rng1; Deactivates Shields")),
            ("Beam Saber + Frenzied Charge (2 Garrisons = 8d)", dict(strength=8, tl_cost=3, flat_crit_dmg=2, notes="1 Energy, +2 Str (2 Garrisons); Beam Saber only")),
            ("Beam Saber + Limiter Release (1 Card = 9d)", dict(strength=9, tl_cost=3, flat_crit_dmg=2, notes="LEGAL 1 Tactics card (ST01-T16) with Unit Card weapon")),
            ("Epic Shot (0 Allies = 7d)", dict(strength=7, tl_cost=3, flat_crit_dmg=2, notes="Signature ST01-T01, TL3 Rng5, 0 allies within Rng3 (max 9 dmg)")),
            ("Epic Shot (1 Ally = 9d)", dict(strength=9, tl_cost=3, flat_crit_dmg=2, notes="Signature ST01-T01, 1 ally within Rng3 (max 11 dmg)")),
            ("Epic Shot (2 Allies = 11d)", dict(strength=11, tl_cost=3, flat_crit_dmg=2, notes="Signature ST01-T01, 2 allies within Rng3 (max legal base 3v3)")),
            ("Epic Shot (2 Allies + 1 Str Upgrade = 12d)", dict(strength=12, tl_cost=3, flat_crit_dmg=2, notes="ST01-T01 + 1 collected Strength Upgrade")),
            ("Epic Shot (2 Allies + 2 Str Upgrades = 13d)", dict(strength=13, tl_cost=3, flat_crit_dmg=2, notes="ST01-T01 + 2 collected Strength Upgrades")),
            ("Epic Shot (1 Ally = 9d) + Fracture (+3)", dict(strength=9, tl_cost=3, flat_crit_dmg=2, fractured=True, notes="Target has Fracture (+3 dmg if combat dmg >= 3)")),
            ("Epic Shot (2 Allies = 11d) + Fracture (+3)", dict(strength=11, tl_cost=3, flat_crit_dmg=2, fractured=True, notes="Target has Fracture (+3 dmg after Shields)")),
            ("Epic Shot (2 Allies + 1 Str Upgrade = 12d) + Fracture (+3)", dict(strength=12, tl_cost=3, flat_crit_dmg=2, fractured=True, notes="1 Str Upgrade + Fracture (+3 dmg after Shields)")),
        ],
        "ST01-U02": [
            ("Beam Saber (Base 4d, Zero System 7+)", dict(strength=4, tl_cost=2, crit_target=7, notes="Moves 2 after dmg")),
            ("Twin Buster Rifle (Base 6d, Zero System 7+)", dict(strength=6, tl_cost=4, crit_target=7, per_crit_dmg_cap=4, notes="9-hex wedge AOE; +1 dmg/crit max +4")),
            ("Twin Buster Rifle + Full Power (9d, Zero System)", dict(strength=9, tl_cost=4, crit_target=7, per_crit_dmg_cap=4, notes="1 Energy (+3 Str)")),
            ("Twin Buster Rifle + Full Power + Limiter (12d, Zero)", dict(strength=12, tl_cost=4, crit_target=7, per_crit_dmg_cap=4, notes="1 Energy + ST01-T16")),
            ("Twin Buster Rifle (No Zero System Control: 6d, 9+)", dict(strength=6, tl_cost=4, crit_target=9, per_crit_dmg_cap=4, notes="Control comparison: standard 20% crit vs 40%")),
        ],
        "ST01-U03": [
            ("Rex Claws (Base 3d)", dict(strength=3, tl_cost=2, notes="Crit: Slow")),
            ("Tail Blade (Base 7d)", dict(strength=7, tl_cost=4, flat_crit_dmg=1, notes="Pull 1 before roll")),
            ("Tail Blade + Fight to the End (9d)", dict(strength=9, tl_cost=4, flat_crit_dmg=1, notes="12+ Damage taken (+2 Str)")),
            ("Tail Blade + Annihilate TL0 Rex Claws (7d+3d)", dict(strength=7, tl_cost=4, flat_crit_dmg=1, followup_attack={"strength": 3, "hit_target": 4, "crit_target": 9}, notes="1 Energy extra TL0 Rex Claws")),
        ],
        "ST01-U04": [
            ("Heat Hawk (Base 4d)", dict(strength=4, tl_cost=2, notes="After dmg: Fracture")),
            ("Zaku Bazooka (Base 7d)", dict(strength=7, tl_cost=4, flat_crit_dmg=2, notes="After dmg: free TL0 Dash")),
            ("Zaku Bazooka + Checkmate (Acc+2 -> 2+, 7d)", dict(strength=7, tl_cost=4, hit_target=2, flat_crit_dmg=2, notes="1 Energy, Destroys 1 Upgrade")),
            ("Zaku Bazooka + Checkmate + Char Kick (+1 auto)", dict(strength=7, tl_cost=4, hit_target=2, flat_crit_dmg=2, auto_bonus_dmg=1, notes="Free Dash triggers Char Kick (+1 auto dmg)")),
        ],
        "ST01-U05": [
            ("Heat Rod (Base 3d)", dict(strength=3, tl_cost=2, notes="Pull 1; Crit: Disarm")),
            ("Beam Sword (Base 7d, TL3)", dict(strength=7, tl_cost=3, flat_crit_dmg=1, notes="Base TL3 Rng1")),
            ("Beam Sword + Exploit Weakness (9d, TL3)", dict(strength=9, tl_cost=3, flat_crit_dmg=1, notes="Target has status effect (+2 Str)")),
            ("War Edge ST01-T11 (Base 8d, TL3)", dict(strength=8, tl_cost=3, flat_crit_dmg=1, notes="5-hex wedge AOE")),
            ("War Edge + Exploit Weakness (10d, TL3)", dict(strength=10, tl_cost=3, flat_crit_dmg=1, notes="5-hex AOE vs debuffed target")),
        ],
        "ST01-U06": [
            ("Handguns (3d + TL0 Repeat 3d on dmg, TL3)", dict(strength=3, tl_cost=3, repeat_on_dmg=True, notes="Repeats at TL0 if first attack deals >=1 dmg")),
            ("Burst Saber (Base 8d, TL4)", dict(strength=8, tl_cost=4, flat_crit_dmg=2, notes="Base TL4 Rng1")),
            ("Burst Saber + AV Type-E (9d, TL4)", dict(strength=9, tl_cost=4, flat_crit_dmg=2, notes="Controls 2+ Objectives (+1 Str)")),
        ],
    }

    results: dict[str, list[dict[str, Any]]] = {}
    offset = 0
    for uid, items in scenarios.items():
        uid_list = []
        for label, kw in items:
            offset += 1
            uid_list.append(run_attack_simulation(label=label, trials=trials, seed=seed + offset * 37, **kw))
        results[uid] = uid_list
    return results


def build_squad_combinatorics(unit_rows: list[dict[str, Any]], vp_cap: int = 25, top_n: int = 25) -> list[dict[str, Any]]:
    """Enumerate all legal 3-unit squads with total VP <= vp_cap."""
    squads = []
    for combo in itertools.combinations(unit_rows, 3):
        total_vp = sum(u["vp"] for u in combo)
        if total_vp > vp_cap:
            continue
        total_hp = sum(u["hp"] for u in combo)
        avg_tl = sum(u["start_tl"] for u in combo) / 3.0
        sum_ed_tl = sum(u["best_base_ed_per_tl"] for u in combo)
        sum_ed = sum(u["best_base_ed"] for u in combo)
        # Composite quantitative score: damage tempo + durability per squad, transparent weights
        squads.append({
            "unit_ids": [u["id"] for u in combo],
            "unit_names": [f"{u['name']} ({u['set']})" for u in combo],
            "sets": sorted(set(u["set"] for u in combo)),
            "total_vp": total_vp,
            "vp_unused": vp_cap - total_vp,
            "total_hp": total_hp,
            "hp_per_vp": round(total_hp / total_vp, 3),
            "avg_start_tl": round(avg_tl, 3),
            "sum_best_base_ed": round(sum_ed, 3),
            "sum_best_ed_per_tl": round(sum_ed_tl, 3),
            "composite_tempo_score": round(sum_ed_tl * 2.0 + (total_hp / 10.0) - avg_tl * 0.5, 3),
        })
    squads.sort(key=lambda s: (-s["sum_best_ed_per_tl"], -s["total_hp"], s["avg_start_tl"]))
    return squads[:top_n]


def run_sanity_checks(st01_scenarios: dict[str, list[dict[str, Any]]]) -> dict[str, Any]:
    """Compare simulated numbers against closed-form analytical identities."""
    vulcan = next(s for s in st01_scenarios["ST01-U01"] if "Vulcan Guns" in s["label"])
    saber = next(s for s in st01_scenarios["ST01-U01"] if s["label"] == "Beam Saber (Base 6d)")
    w0_ctrl = next(s for s in st01_scenarios["ST01-U02"] if "No Zero System" in s["label"])
    w0_zs = next(s for s in st01_scenarios["ST01-U02"] if "Base 6d, Zero System" in s["label"])

    vulcan_exact_crit = 1.0 - (0.8 ** 3)  # 0.488
    vulcan_exact_ed = 3 * 0.7 + vulcan_exact_crit * (2 * 0.7)  # 2.1 + 0.6832 = 2.7832
    saber_exact_crit = 1.0 - (0.8 ** 6)  # 0.737856
    saber_exact_ed = 6 * 0.7 + 2 * saber_exact_crit  # 5.675712
    w0_ctrl_exact_crit = 1.0 - (0.8 ** 6)
    w0_zs_exact_crit = 1.0 - (0.6 ** 6)  # 0.953344

    checks = [
        {
            "metric": "ST01-U01 Vulcan Str 3 P(Crit >= 1)",
            "exact": round(vulcan_exact_crit, 4),
            "simulated": vulcan["p_crit_at_least_1"],
            "abs_diff": round(abs(vulcan["p_crit_at_least_1"] - vulcan_exact_crit), 4),
            "pass": abs(vulcan["p_crit_at_least_1"] - vulcan_exact_crit) <= 0.006,
        },
        {
            "metric": "ST01-U01 Vulcan Str 3 ED",
            "exact": round(vulcan_exact_ed, 4),
            "simulated": vulcan["expected_damage"],
            "abs_diff": round(abs(vulcan["expected_damage"] - vulcan_exact_ed), 4),
            "pass": abs(vulcan["expected_damage"] - vulcan_exact_ed) <= 0.03,
        },
        {
            "metric": "ST01-U01 Beam Saber Str 6 ED",
            "exact": round(saber_exact_ed, 4),
            "simulated": saber["expected_damage"],
            "abs_diff": round(abs(saber["expected_damage"] - saber_exact_ed), 4),
            "pass": abs(saber["expected_damage"] - saber_exact_ed) <= 0.03,
        },
        {
            "metric": "ST01-U02 Twin Buster 6d Control P(Crit >= 1) [9+]",
            "exact": round(w0_ctrl_exact_crit, 4),
            "simulated": w0_ctrl["p_crit_at_least_1"],
            "abs_diff": round(abs(w0_ctrl["p_crit_at_least_1"] - w0_ctrl_exact_crit), 4),
            "pass": abs(w0_ctrl["p_crit_at_least_1"] - w0_ctrl_exact_crit) <= 0.006,
        },
        {
            "metric": "ST01-U02 Twin Buster 6d Zero System P(Crit >= 1) [7+]",
            "exact": round(w0_zs_exact_crit, 4),
            "simulated": w0_zs["p_crit_at_least_1"],
            "abs_diff": round(abs(w0_zs["p_crit_at_least_1"] - w0_zs_exact_crit), 4),
            "pass": abs(w0_zs["p_crit_at_least_1"] - w0_zs_exact_crit) <= 0.006,
        },
    ]
    return {"all_passed": all(c["pass"] for c in checks), "checks": checks}


def write_summary_markdown(report: dict[str, Any], squads_data: dict[str, Any], out_path: Path) -> None:
    lines: list[str] = []
    lines.append("# Gundam Assemble — Statistical Analysis Summary (Monte Carlo Engine)")
    lines.append("")
    lines.append(f"- **Source:** `database/master_database.json` (version `{report['database_version']}`)")
    lines.append(f"- **Rules:** D10 (`4+` Hit = 70%, `9–10` Crit = 20%; Zero System `7–10` = 40%; Crit die IS a Hit die)")
    lines.append(f"- **Simulation:** `n = {report['trials']:,}` trials per attack, deterministic seed `{report['seed']}`")
    lines.append(f"- **Analytical Sanity Checks:** `{'ALL PASSED' if report['sanity_checks']['all_passed'] else 'FAILED'}`")
    lines.append("")
    lines.append("## 1. Closed-Form Math Sanity Checks")
    lines.append("")
    lines.append("| Metric | Exact | Simulated | Abs Diff | Pass |")
    lines.append("| :--- | :---: | :---: | :---: | :---: |")
    for c in report["sanity_checks"]["checks"]:
        lines.append(f"| {c['metric']} | `{c['exact']:.4f}` | `{c['simulated']:.4f}` | `{c['abs_diff']:.4f}` | `{'PASS' if c['pass'] else 'FAIL'}` |")

    lines.append("")
    lines.append("## 2. ST01 6-Unit Efficiency Table (Base Kit, No Cards)")
    lines.append("")
    lines.append("| ID | Unit | VP | HP | Start TL | HP/VP | Best Base Weapon | ED | ED/TL | ED vs 1-Shield | P(Kill 12 HP) | CV |")
    lines.append("| :--- | :--- | :-: | :-: | :-: | :-: | :--- | :-: | :-: | :-: | :-: | :-: |")
    for u in report["units"]:
        if u["set"] != "ST01":
            continue
        bw = next(w for w in u["weapons"] if w["label"] == u["best_weapon_name"])
        lines.append(
            f"| `{u['id']}` | {u['name']} | {u['vp']} | {u['hp']} | {u['start_tl']} | **`{u['hp_per_vp']:.3f}`** | "
            f"{bw['label']} (`{bw['tl_cost']} TL`) | `{bw['expected_damage']:.2f}` | **`{bw['ed_per_tl']:.2f}`** | "
            f"`{bw['ed_vs_1shield']:.2f}` | `{bw['p_kill_12hp']*100:.1f}%` | `{bw['cv']:.2f}` |"
        )

    lines.append("")
    lines.append("## 3. Named ST01 Key Combo / Buff Scenarios")
    lines.append("")
    for uid, items in report["st01_named_scenarios"].items():
        uname = next(u["name"] for u in report["units"] if u["id"] == uid)
        lines.append(f"### `{uid}` {uname}")
        lines.append("")
        lines.append("| Scenario | Dice | TL | ED | ED/TL | ED vs 1-Sh | P(Crit 1+) | P(Kill 12) | P(Kill 15) | SD | CV |")
        lines.append("| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |")
        for s in items:
            lines.append(
                f"| {s['label']} | {s['strength']} | {s['tl_cost']} | **`{s['expected_damage']:.2f}`** | `{s['ed_per_tl']:.2f}` | "
                f"`{s['ed_vs_1shield']:.2f}` | `{s['p_crit_at_least_1']*100:.1f}%` | `{s['p_kill_12hp']*100:.1f}%` | "
                f"`{s['p_kill_15hp']*100:.1f}%` | `{s['std_dev']:.2f}` | `{s['cv']:.2f}` |"
            )
        lines.append("")

    lines.append("## 4. Legal ST01 3-Unit Squads (`<= 25 VP`, Ranked by Sum Best Base `ED/TL`)")
    lines.append("")
    lines.append("| Rank | Squad (`<= 25 VP`) | Total VP | Total HP | HP/VP | Avg Start TL | Sum Best ED | Sum Best ED/TL |")
    lines.append("| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: |")
    for idx, sq in enumerate(squads_data["st01_all_legal_squads"], 1):
        names = " + ".join(sq["unit_ids"])
        lines.append(
            f"| {idx} | `{names}` | {sq['total_vp']} | {sq['total_hp']} | `{sq['hp_per_vp']:.3f}` | "
            f"`{sq['avg_start_tl']:.2f}` | `{sq['sum_best_base_ed']:.2f}` | **`{sq['sum_best_ed_per_tl']:.2f}`** |"
        )

    lines.append("")
    lines.append("## 5. Top 10 Cross-Set Verified Squads (`<= 25 VP`, Ranked by Sum Best Base `ED/TL`)")
    lines.append("")
    lines.append("| Rank | Squad (`<= 25 VP`) | Total VP | Total HP | Avg Start TL | Sum Best ED/TL |")
    lines.append("| :-: | :--- | :-: | :-: | :-: | :-: |")
    for idx, sq in enumerate(squads_data["all_verified_top_squads"][:10], 1):
        names = " + ".join(n.split(" (")[0] for n in sq["unit_names"])
        lines.append(
            f"| {idx} | {names} (`{'/'.join(sq['unit_ids'])}`) | {sq['total_vp']} | {sq['total_hp']} | "
            f"`{sq['avg_start_tl']:.2f}` | **`{sq['sum_best_ed_per_tl']:.2f}`** |"
        )
    lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Gundam Assemble D10 Monte Carlo Stats Engine")
    parser.add_argument("--trials", type=int, default=DEFAULT_TRIALS)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    db = json.loads(DB_PATH.read_text(encoding="utf-8"))
    units_raw = db["units"]

    unit_reports: list[dict[str, Any]] = []
    seed_cursor = args.seed

    for u in units_raw:
        if u.get("verification_status") != "verified":
            continue
        if u.get("set") == "PR":
            continue
        uid = u["id"]
        hp = int(u["hp"])
        vp = int(u["vp"])
        start_tl = int(u["tl"])

        weapons_out: list[dict[str, Any]] = []
        for atk in u.get("attacks", []):
            seed_cursor += 17
            mech = parse_weapon_mechanics(atk.get("effects", ""), uid)
            sim = run_attack_simulation(
                label=atk["name"],
                strength=int(atk["strength"]),
                tl_cost=int(atk["tl_cost"]),
                hit_target=mech["hit_target"],
                crit_target=mech["crit_target"],
                flat_crit_dmg=mech["flat_crit_dmg"],
                per_crit_dmg_cap=mech["per_crit_dmg_cap"],
                crit_extra_dice=mech["crit_extra_dice"],
                repeat_on_dmg=mech["repeat_on_dmg"],
                trials=args.trials,
                seed=seed_cursor,
                notes=atk.get("effects", ""),
            )
            sim["range"] = atk.get("range", "")
            weapons_out.append(sim)

        best_ed = max(weapons_out, key=lambda w: w["expected_damage"]) if weapons_out else None
        best_ed_tl = max(weapons_out, key=lambda w: w["ed_per_tl"]) if weapons_out else None
        chosen = best_ed_tl or best_ed

        unit_reports.append({
            "id": uid,
            "set": u["set"],
            "name": u["name"],
            "subtitle": u.get("subtitle", ""),
            "model_number": u.get("model_number", ""),
            "unit_class": u.get("unit_class", ""),
            "hp": hp,
            "vp": vp,
            "start_tl": start_tl,
            "hp_per_vp": round(hp / vp, 4) if vp > 0 else 0.0,
            "best_weapon_name": chosen["label"] if chosen else "",
            "best_base_ed": best_ed["expected_damage"] if best_ed else 0.0,
            "best_base_ed_per_tl": best_ed_tl["ed_per_tl"] if best_ed_tl else 0.0,
            "best_weapon_ed": chosen["expected_damage"] if chosen else 0.0,
            "best_weapon_ed_vs_1shield": chosen["ed_vs_1shield"] if chosen else 0.0,
            "best_weapon_cv": chosen["cv"] if chosen else 0.0,
            "crit_dependency_gap": chosen["crit_bonus_ev"] if chosen else 0.0,
            "p_kill_12hp_best": chosen["p_kill_12hp"] if chosen else 0.0,
            "weapons": weapons_out,
        })

    st01_named = build_named_st01_scenarios(trials=args.trials, seed=args.seed + 10000)
    sanity = run_sanity_checks(st01_named)

    st01_units = [u for u in unit_reports if u["set"] == "ST01"]
    combat_verified_units = [
        u for u in unit_reports
        if u["set"] in {"ST01", "PA01", "EX01", "EX02", "DX01"}
        and u["unit_class"] != "Transforming Sub-Unit"
    ]

    st01_squads = build_squad_combinatorics(st01_units, vp_cap=25, top_n=50)
    all_top_squads = build_squad_combinatorics(combat_verified_units, vp_cap=25, top_n=25)

    report = {
        "database_version": db.get("database_version", "unknown"),
        "trials": args.trials,
        "seed": args.seed,
        "rules": {
            "d10_hit_default": "4+ (70%)",
            "d10_crit_default": "9+ (20%)",
            "zero_system_crit": "7+ (40%)",
            "crit_counts_as_hit": True,
        },
        "sanity_checks": sanity,
        "unit_count_verified": len(unit_reports),
        "units": unit_reports,
        "st01_named_scenarios": st01_named,
    }

    squads_data = {
        "vp_cap": 25,
        "st01_legal_count": len(st01_squads),
        "st01_all_legal_squads": st01_squads,
        "all_verified_unit_count": len(combat_verified_units),
        "all_verified_top_squads": all_top_squads,
    }

    (OUT_DIR / "unit_stats_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    (OUT_DIR / "st01_25vp_squads.json").write_text(json.dumps(squads_data, indent=2, ensure_ascii=False), encoding="utf-8")

    csv_path = OUT_DIR / "unit_stats_summary.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow([
            "ID", "Set", "Name", "VP", "HP", "Start_TL", "HP_per_VP",
            "Best_ED_per_TL_Weapon", "Best_Weapon_ED", "Best_Base_ED_per_TL",
            "Best_Base_ED_Max", "Best_Weapon_ED_vs_1Shield", "Crit_Dependency_Gap",
            "P_Kill_12HP_Best", "CV_Volatility",
        ])
        for u in unit_reports:
            writer.writerow([
                u["id"], u["set"], u["name"], u["vp"], u["hp"], u["start_tl"], u["hp_per_vp"],
                u["best_weapon_name"], u["best_weapon_ed"], u["best_base_ed_per_tl"],
                u["best_base_ed"], u["best_weapon_ed_vs_1shield"], u["crit_dependency_gap"],
                u["p_kill_12hp_best"], u["best_weapon_cv"],
            ])

    write_summary_markdown(report, squads_data, OUT_DIR / "ANALYTICS_SUMMARY.md")

    print(f"Verified units simulated: {len(unit_reports)} (ST01: {len(st01_units)})")
    print(f"ST01 legal <=25 VP squads: {len(st01_squads)} / 20 possible 3-unit combos")
    print(f"Sanity checks ALL PASSED: {sanity['all_passed']}")
    for c in sanity["checks"]:
        status = "PASS" if c["pass"] else "FAIL"
        print(f"  [{status}] {c['metric']}: exact={c['exact']:.4f}, sim={c['simulated']:.4f}, diff={c['abs_diff']:.4f}")
    if not sanity["all_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
