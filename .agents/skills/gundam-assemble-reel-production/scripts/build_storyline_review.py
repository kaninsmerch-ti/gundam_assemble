"""
Gundam Assemble — Interactive HTML Storyline Review Generator (HITL Gate 2)
==========================================================================
Generates a self-contained, single-file HTML Storyline Review Board from a
structured episode storyline JSON so the creator can verify:
  1. Miniature Cast Focus (flags unrelated or unmentioned miniatures per scene)
  2. Cross-Platform 9:16 Safe-Zone Overlay Placement (Universal, IG Reels + 4:5,
     TikTok, YouTube Shorts) at exact 1:4 scale (270x480 px = 1080x1920 / 4)
  3. Thai VO script, visual props, rigid-statue camera plan, and per-scene
     Approve / Needs-Change review notes exported as Markdown.

Usage:
  python .agents/skills/gundam-assemble-reel-production/scripts/build_storyline_review.py \
      --input "canva/Gundam Assemble/EP02/ep02-storyline.json" \
      --output "canva/Gundam Assemble/EP02/ep02-storyline-review.html"
"""

from __future__ import annotations

import argparse
import base64
import html
import json
import mimetypes
import os
import re
from pathlib import Path
from typing import Any

DEFAULT_UNIT_ALIASES: dict[str, list[str]] = {
    "ST01-U01": ["rx-78-2", "rx-78", "อาร์เอ็กซ์", "เจ็ดแปด", "gundam"],
    "ST01-U02": ["wing zero", "wing gundam zero", "วิงซีโร่", "วิงกันดั้ม"],
    "ST01-U03": ["barbatos", "บาร์บาทอส", "ลูปัสเร็กซ์"],
    "ST01-U04": ["char's zaku", "zaku ii", "zaku", "แซ็คชาร์", "แซ็คทู", "ชาร์"],
    "ST01-U05": ["epyon", "เอเปี้ยน"],
    "ST01-U06": ["vidar", "วิดาร์"],
    "DX01-U09": ["zeong", "ซิอองก์"],
    "EX02-U01": ["aerial", "แอเรียล"],
    "EX02-U03": ["darilbalde", "ดาริลบัลเด"],
}

ROLE_LABELS: dict[str, str] = {
    "hero": "HERO",
    "teammate": "TEAMMATE",
    "rival": "RIVAL",
    "enemy": "ENEMY",
    "extra": "EXTRA",
}


def load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"JSON file not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def build_unit_index(db: dict[str, Any]) -> dict[str, dict[str, Any]]:
    units = db.get("units", [])
    return {u["id"]: u for u in units if u.get("id")}


def resolve_image_src(
    img_rel_path: str,
    root_dir: Path,
    output_dir: Path,
    embed_images: bool,
) -> str:
    img_path = (root_dir / img_rel_path).resolve()
    if not img_path.exists():
        raise FileNotFoundError(f"Referenced miniature image does not exist: {img_path}")
    if embed_images:
        mime, _ = mimetypes.guess_type(str(img_path))
        mime = mime or "image/jpeg"
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        return f"data:{mime};base64,{b64}"
    rel = os.path.relpath(img_path, start=output_dir.resolve())
    return Path(rel).as_posix()


def unit_mentioned_in_text(
    unit_id: str,
    unit_name: str,
    custom_keywords: list[str] | None,
    *texts: str,
) -> bool:
    haystack = " ".join(t for t in texts if t).lower()
    if not haystack.strip():
        return False
    candidates: list[str] = []
    if custom_keywords:
        candidates.extend(custom_keywords)
    candidates.extend(DEFAULT_UNIT_ALIASES.get(unit_id, []))
    candidates.append(unit_id.lower())
    candidates.append(unit_name.lower())
    for word in re.split(r"[\s()/]+", unit_name.lower()):
        if len(word) >= 4 and word not in {"gundam", "mode", "type"}:
            candidates.append(word)
    return any(kw.strip().lower() in haystack for kw in candidates if kw and kw.strip())


def format_headline_html(text: str, accent: str = "") -> str:
    safe_text = html.escape(text)
    if accent and accent in text:
        safe_accent = html.escape(accent)
        return safe_text.replace(safe_accent, f'<span class="hl-gold">{safe_accent}</span>', 1)
    return safe_text


def audit_storyline(
    storyline: dict[str, Any],
    unit_index: dict[str, dict[str, Any]],
    root_dir: Path,
    output_dir: Path,
    embed_images: bool,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    hero_id = storyline.get("hero_unit_id", "").strip()
    if not hero_id or hero_id not in unit_index:
        raise ValueError(f"Invalid or missing hero_unit_id in storyline JSON: {hero_id!r}")

    scenes = storyline.get("scenes", [])
    if not scenes:
        raise ValueError("Storyline JSON contains no scenes.")

    episode_cast_map: dict[str, dict[str, Any]] = {}
    audited_scenes: list[dict[str, Any]] = []
    unmentioned_alerts = 0
    extra_unit_scenes = 0
    role_conflicts = 0

    for idx, sc in enumerate(scenes, start=1):
        sc_id = sc.get("id") or f"S{idx:02d}"
        cast_raw = sc.get("cast")
        prop_scene_label = (sc.get("prop_scene_label") or "").strip()
        if not cast_raw and not prop_scene_label:
            raise ValueError(f"Scene {sc_id} has an empty 'cast' list and no 'prop_scene_label'.")
        cast_raw = cast_raw or []

        vo_thai = sc.get("vo_thai", "")
        caption = sc.get("caption", "")
        callout = sc.get("lower_callout", "")
        headline = sc.get("upper_headline", "")

        resolved_cast: list[dict[str, Any]] = []
        scene_alerts: list[str] = []
        non_hero_count = 0

        for entry in cast_raw:
            uid = entry.get("unit_id", "").strip()
            if uid not in unit_index:
                raise ValueError(f"Unknown unit_id {uid!r} in scene {sc_id}")
            db_unit = unit_index[uid]
            mref = db_unit.get("miniature_reference") or {}
            rel_img = mref.get("primary_image")
            if not rel_img:
                raise ValueError(f"Unit {uid} is missing miniature_reference.primary_image in master_database.json")

            img_src = resolve_image_src(rel_img, root_dir, output_dir, embed_images)
            scale = mref.get("scale_specs") or {}
            height_mm = scale.get("est_total_height_mm")
            width_mm = scale.get("est_max_width_mm")
            base_mm = scale.get("base_footprint_mm", "48x42")
            tier = scale.get("scale_tier", "?")

            role = (entry.get("role") or ("hero" if uid == hero_id else "extra")).lower()
            is_hero = uid == hero_id
            if not is_hero:
                non_hero_count += 1
                mentioned = unit_mentioned_in_text(
                    uid,
                    db_unit["name"],
                    entry.get("keywords"),
                    vo_thai,
                    caption,
                    callout,
                    headline,
                )
                if not mentioned:
                    unmentioned_alerts += 1
                    scene_alerts.append(
                        f"UNRELATED MINIATURE — {uid} ({db_unit['name']}) is NOT mentioned in this scene's Thai VO!"
                    )
            else:
                mentioned = True

            cast_item = {
                "unit_id": uid,
                "name": db_unit["name"],
                "set": db_unit.get("set", ""),
                "role": role,
                "role_label": ROLE_LABELS.get(role, role.upper()),
                "is_hero": is_hero,
                "mentioned": mentioned,
                "img_src": img_src,
                "height_mm": height_mm,
                "width_mm": width_mm,
                "base_mm": base_mm,
                "scale_tier": tier,
            }
            resolved_cast.append(cast_item)

            if uid not in episode_cast_map:
                episode_cast_map[uid] = {
                    "unit_id": uid,
                    "name": db_unit["name"],
                    "set": db_unit.get("set", ""),
                    "img_src": img_src,
                    "height_mm": height_mm,
                    "scale_tier": tier,
                    "roles": set(),
                    "scenes": [],
                    "unmentioned_in": [],
                }
            episode_cast_map[uid]["roles"].add(role)
            if sc_id not in episode_cast_map[uid]["scenes"]:
                episode_cast_map[uid]["scenes"].append(sc_id)
            if not mentioned:
                episode_cast_map[uid]["unmentioned_in"].append(sc_id)

        if non_hero_count > 0:
            extra_unit_scenes += 1

        cast_status = "solo_hero"
        if scene_alerts:
            cast_status = "alert"
        elif not resolved_cast and prop_scene_label:
            cast_status = "prop_only"
        elif non_hero_count > 0:
            cast_status = "multi_approved"

        kf_rel = (sc.get("keyframe_image") or "").strip()
        keyframe_src = (
            resolve_image_src(kf_rel, root_dir, output_dir, embed_images)
            if kf_rel
            else ""
        )

        audited_scenes.append(
            {
                **sc,
                "id": sc_id,
                "resolved_cast": resolved_cast,
                "scene_alerts": scene_alerts,
                "cast_status": cast_status,
                "is_solo_hero": non_hero_count == 0 and any(c["is_hero"] for c in resolved_cast),
                "keyframe_src": keyframe_src,
            }
        )

    episode_cast_list: list[dict[str, Any]] = []
    for uid, info in episode_cast_map.items():
        roles_sorted = sorted(info["roles"])
        has_conflict = len(roles_sorted) > 1 and not (uid == hero_id and roles_sorted == ["hero"])
        if has_conflict:
            role_conflicts += 1
        episode_cast_list.append(
            {
                **info,
                "roles": roles_sorted,
                "has_conflict": has_conflict,
                "is_hero": uid == hero_id,
            }
        )

    episode_cast_list.sort(key=lambda x: (0 if x["is_hero"] else 1, x["unit_id"]))

    summary = {
        "total_scenes": len(audited_scenes),
        "unique_units": len(episode_cast_list),
        "extra_unit_scenes": extra_unit_scenes,
        "unmentioned_alerts": unmentioned_alerts,
        "role_conflicts": role_conflicts,
        "passed": unmentioned_alerts == 0 and role_conflicts == 0,
    }
    return audited_scenes, episode_cast_list, summary


def render_html(
    storyline: dict[str, Any],
    unit_index: dict[str, dict[str, Any]],
    audited_scenes: list[dict[str, Any]],
    episode_cast: list[dict[str, Any]],
    summary: dict[str, Any],
) -> str:
    ep_code = storyline.get("episode_code", "EP")
    ep_title = storyline.get("episode_title", "Gundam Assemble Storyline Review")
    hero_id = storyline["hero_unit_id"]
    hero_name = unit_index[hero_id]["name"]
    target_runtime = storyline.get("target_runtime", "~45s")
    hook_pattern = storyline.get("hook_pattern", "Unit Review")

    audit_badge_cls = "pill-pass" if summary["passed"] else "pill-alert"
    audit_badge_text = (
        f"CAST AUDIT PASS · {summary['unique_units']} Units Across {summary['total_scenes']} Scenes"
        if summary["passed"]
        else f"CAST ALERT · {summary['unmentioned_alerts']} Unmentioned · {summary['role_conflicts']} Conflicts"
    )

    cast_cards_html: list[str] = []
    for uc in episode_cast:
        roles_str = " / ".join(ROLE_LABELS.get(r, r.upper()) for r in uc["roles"])
        scenes_str = ", ".join(uc["scenes"])
        card_cls = "cast-card"
        warn_html = ""
        if uc["unmentioned_in"]:
            card_cls += " cast-card-alert"
            warn_html = f'<div class="cast-warn">NOT IN VO: {", ".join(uc["unmentioned_in"])}</div>'
        elif uc["has_conflict"]:
            card_cls += " cast-card-alert"
            warn_html = f'<div class="cast-warn">ROLE CONFLICT: {roles_str}</div>'
        elif uc["is_hero"]:
            card_cls += " cast-card-hero"

        role_badge_cls = "role-hero" if uc["is_hero"] else ("role-alert" if warn_html else "role-support")
        mm_text = f"{uc['height_mm']} mm · Tier {uc['scale_tier']}" if uc["height_mm"] else ""
        cast_cards_html.append(
            f"""
            <div class="{card_cls}">
              <img src="{html.escape(uc['img_src'])}" alt="{html.escape(uc['name'])}" />
              <div class="cast-meta">
                <div class="cast-top-row">
                  <span class="unit-code">{html.escape(uc['unit_id'])}</span>
                  <span class="role-chip {role_badge_cls}">{html.escape(roles_str)}</span>
                </div>
                <div class="cast-name">{html.escape(uc['name'])}</div>
                <div class="cast-sub">{html.escape(mm_text)}</div>
                <div class="cast-scenes">Scenes: <b>{html.escape(scenes_str)}</b></div>
                {warn_html}
              </div>
            </div>
            """
        )

    scene_cards_html: list[str] = []
    for sc in audited_scenes:
        sc_id = sc["id"]
        cast_count = len(sc["resolved_cast"])
        stage_cls = "stage-multi" if cast_count > 1 else "stage-solo"

        stage_minis_html: list[str] = []
        cast_pills_html: list[str] = []
        prop_scene_label = (sc.get("prop_scene_label") or "").strip()
        if cast_count == 0 and prop_scene_label:
            stage_minis_html.append(
                f"""
                <div style="width:100%;height:100%;border:1.5px dashed rgba(245,184,65,0.65);border-radius:10px;background:rgba(15,23,42,0.72);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:10px;text-align:center;gap:6px;">
                  <span style="font-size:8.5px;font-weight:800;letter-spacing:0.6px;color:#111827;background:#f5b841;padding:2px 7px;border-radius:4px;">REAL GUNPLA PROP</span>
                  <span style="font-size:10.5px;font-weight:700;color:#f8fafc;line-height:1.3;">{html.escape(prop_scene_label)}</span>
                </div>
                """
            )
            cast_pills_html.append(
                f"""
                <div class="cpill cpill-hero">
                  <div>
                    <div class="cpill-name">NON-MINIATURE SCENE</div>
                    <div class="cpill-sub">{html.escape(prop_scene_label)}</div>
                  </div>
                </div>
                """
            )
        for c in sc["resolved_cast"]:
            mini_cls = "mini-fig mini-hero" if c["is_hero"] else "mini-fig mini-support"
            stage_minis_html.append(
                f"""
                <div class="{mini_cls}">
                  <img src="{html.escape(c['img_src'])}" alt="{html.escape(c['name'])}" />
                  <span class="mini-tag">{html.escape(c['unit_id'])}</span>
                </div>
                """
            )

            if c["is_hero"] and cast_count == 1:
                pill_cls = "cpill cpill-hero"
                badge = "SOLO HERO"
            elif not c["mentioned"]:
                pill_cls = "cpill cpill-alert"
                badge = "UNMENTIONED IN VO!"
            elif c["is_hero"]:
                pill_cls = "cpill cpill-hero"
                badge = "HERO"
            else:
                pill_cls = "cpill cpill-team"
                badge = c["role_label"]

            mm_label = f"{c['height_mm']}mm" if c["height_mm"] else ""
            cast_pills_html.append(
                f"""
                <div class="{pill_cls}">
                  <img src="{html.escape(c['img_src'])}" alt="{html.escape(c['name'])}" />
                  <div>
                    <div class="cpill-name">{html.escape(c['unit_id'])} · {html.escape(c['name'])}</div>
                    <div class="cpill-sub">{html.escape(badge)} · {html.escape(mm_label)}</div>
                  </div>
                </div>
                """
            )

        alerts_html = ""
        if sc["scene_alerts"]:
            alert_items = "".join(f"<div>! {html.escape(a)}</div>" for a in sc["scene_alerts"])
            alerts_html = f'<div class="scene-alert-box">{alert_items}</div>'

        headline_html = format_headline_html(
            sc.get("upper_headline", ""),
            sc.get("upper_accent", ""),
        )
        upper_sub = sc.get("upper_sub", "")
        upper_sub_html = f'<div class="phone-upper-sub">{html.escape(upper_sub)}</div>' if upper_sub else ""

        lower_tag = sc.get("lower_tag", "")
        lower_callout = sc.get("lower_callout", "")
        lower_tag_html = f'<span class="phone-lower-tag">{html.escape(lower_tag)}</span>' if lower_tag else ""
        lower_html = (
            f"""
            <div class="phone-lower-pill">
              {lower_tag_html}
              <span class="phone-lower-text">{html.escape(lower_callout)}</span>
            </div>
            """
            if lower_callout
            else ""
        )

        card_status_cls = "scene-card scene-card-alert" if sc["scene_alerts"] else "scene-card"
        cast_summary_badge = (
            '<span class="focus-badge focus-solo">REAL GUNPLA PROP (0 MINIS)</span>'
            if (cast_count == 0 and prop_scene_label)
            else (
                '<span class="focus-badge focus-solo">SOLO HERO FOCUS</span>'
                if sc["is_solo_hero"]
                else (
                    '<span class="focus-badge focus-alert">CAST ALERT</span>'
                    if sc["scene_alerts"]
                    else f'<span class="focus-badge focus-multi">{cast_count} UNITS (VO MATCHED)</span>'
                )
            )
        )

        phonetic_vo = sc.get("vo_phonetic", "")
        phonetic_html = (
            f'<div class="vo-phonetic"><b>TTS Phonetic:</b> {html.escape(phonetic_vo)}</div>'
            if phonetic_vo
            else ""
        )

        keyframe_src = sc.get("keyframe_src", "")
        phone_keyframe_html = (
            f'<img class="phone-keyframe" src="{html.escape(keyframe_src)}" alt="Keyframe {html.escape(sc_id)}" />'
            if keyframe_src
            else ""
        )
        phone_stage_html = (
            ""
            if keyframe_src
            else f'<div class="phone-stage {stage_cls}">{"".join(stage_minis_html)}</div>'
        )
        scale_note_html = (
            f'<div class="phone-scale-note">9:16 Keyframe Preview (270×480 px) · <a href="{html.escape(keyframe_src)}" target="_blank" style="color:var(--gold);text-decoration:none;font-weight:700;">Open Full-Res ↗</a></div>'
            if keyframe_src
            else '<div class="phone-scale-note">1:4 Scaled 1080×1920 Preview (270×480 px)</div>'
        )

        scene_cards_html.append(
            f"""
            <article class="{card_status_cls}" data-scene-id="{html.escape(sc_id)}">
              <div class="phone-col">
                <div class="phone-frame" aria-label="9:16 Safe Zone Preview for {html.escape(sc_id)}">
                  <div class="phone-bg"></div>
                  {phone_keyframe_html}

                  <div class="phone-upper">
                    <div class="phone-upper-title">{headline_html}</div>
                    {upper_sub_html}
                  </div>

                  {phone_stage_html}

                  <div class="phone-lower">
                    {lower_html}
                  </div>

                  <div class="sz-overlay">
                    <div class="sz-top"><span class="sz-lbl sz-top-lbl">DO NOT PLACE · TOP 0-288px</span></div>
                    <div class="sz-bottom"><span class="sz-lbl sz-bot-lbl">DO NOT PLACE · BOTTOM 1340-1920px</span></div>
                    <div class="sz-left"></div>
                    <div class="sz-right">
                      <div class="mock-icons">
                        <span>♥</span><span>💬</span><span>🔖</span><span>↗</span>
                      </div>
                    </div>
                    <div class="sz-ig-crop-top"><span>IG 4:5 FEED CROP (285px)</span></div>
                    <div class="sz-ig-crop-bot"><span>IG 4:5 FEED CROP (285px)</span></div>
                    <div class="sz-band1-guide"><span>BAND 1 · Y:290-465</span></div>
                    <div class="sz-band3-guide"><span>BAND 3 · Y:1090-1330</span></div>
                  </div>
                </div>
                {scale_note_html}
              </div>

              <div class="detail-col">
                <div class="scene-head">
                  <div class="scene-title-group">
                    <span class="scene-id">{html.escape(sc_id)}</span>
                    <span class="scene-time">{html.escape(sc.get('time', ''))}</span>
                    <span class="scene-beat">{html.escape(sc.get('beat', ''))}</span>
                  </div>
                  {cast_summary_badge}
                </div>

                {alerts_html}

                <div class="detail-block">
                  <div class="block-label">MINIATURE CAST IN THIS SCENE</div>
                  <div class="cast-pills-row">
                    {''.join(cast_pills_html)}
                  </div>
                </div>

                <div class="detail-block">
                  <div class="block-label">SPOKEN THAI VOICEOVER</div>
                  <div class="vo-box">
                    <div class="vo-main">"{html.escape(sc.get('vo_thai', ''))}"</div>
                    {phonetic_html}
                  </div>
                </div>

                <div class="detail-grid-2">
                  <div class="detail-block">
                    <div class="block-label">BAND 1 · UPPER HOOK (Y: 290–465)</div>
                    <div class="copy-box">
                      <div><b>Headline:</b> {html.escape(sc.get('upper_headline', ''))}</div>
                      {f"<div><b>Sub:</b> {html.escape(upper_sub)}</div>" if upper_sub else ""}
                    </div>
                  </div>
                  <div class="detail-block">
                    <div class="block-label">BAND 3 · LOWER CALLOUT (Y: 1090–1330)</div>
                    <div class="copy-box">
                      {f"<div><b>Tag:</b> {html.escape(lower_tag)}</div>" if lower_tag else ""}
                      <div><b>Text:</b> {html.escape(lower_callout)}</div>
                    </div>
                  </div>
                </div>

                <div class="detail-block">
                  <div class="block-label">VISUAL PROPS &amp; RIGID-STATUE CAMERA PLAN</div>
                  <div class="visual-box">
                    <div><b>Props / Setup:</b> {html.escape(sc.get('props', ''))}</div>
                    <div><b>Camera Motion:</b> {html.escape(sc.get('camera_plan', ''))}</div>
                  </div>
                </div>

                <div class="review-bar">
                  <div class="review-btns">
                    <button type="button" class="btn-rev btn-approve" onclick="setSceneStatus('{html.escape(sc_id)}', 'approved')">Approve</button>
                    <button type="button" class="btn-rev btn-flag" onclick="setSceneStatus('{html.escape(sc_id)}', 'changes')">Needs Change</button>
                  </div>
                  <input type="text" class="review-note" placeholder="Optional note for {html.escape(sc_id)} (e.g. remove extra mini, shorten text)..." oninput="setSceneNote('{html.escape(sc_id)}', this.value)" />
                </div>
              </div>
            </article>
            """
        )

    storage_key = f"ga_storyline_review_{re.sub(r'[^a-zA-Z0-9_-]', '_', ep_code)}"

    return f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{html.escape(ep_code)} — Storyline &amp; Safe-Zone Review</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Kanit:wght@500;600;700;800&family=Prompt:wght@400;500;600;700&display=swap" rel="stylesheet" />
<style>
  :root {{
    --bg: #0b0e14;
    --surface: #141923;
    --surface-2: #1b2230;
    --border: rgba(255, 255, 255, 0.10);
    --text: #f1f5f9;
    --muted: #94a3b8;
    --gold: #f5b841;
    --crimson: #ef4444;
    --green: #10b981;
    --cyan: #38bdf8;
    --font-ui: 'Prompt', 'Kanit', 'Leelawadee UI', 'Segoe UI', sans-serif;
    --font-display: 'Kanit', 'Prompt', 'Leelawadee UI', sans-serif;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: var(--bg);
    color: var(--text);
    font-family: var(--font-ui);
    line-height: 1.5;
    padding-bottom: 64px;
  }}
  .toolbar {{
    position: sticky;
    top: 0;
    z-index: 50;
    background: rgba(11, 14, 20, 0.92);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--border);
    padding: 14px 24px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
  }}
  .tb-left {{ display: flex; flex-direction: column; gap: 4px; }}
  .tb-title-row {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}
  .ep-pill {{
    background: linear-gradient(135deg, #ef4444 0%, #991b1b 100%);
    color: #fff;
    font-weight: 700;
    font-size: 12px;
    padding: 3px 10px;
    border-radius: 999px;
    letter-spacing: 0.6px;
  }}
  h1 {{ font-family: var(--font-display); font-size: 20px; font-weight: 700; }}
  .tb-sub {{ font-size: 13px; color: var(--muted); display: flex; gap: 12px; flex-wrap: wrap; align-items: center; }}
  .pill-pass {{
    background: rgba(16, 185, 129, 0.16);
    color: #34d399;
    border: 1px solid rgba(16, 185, 129, 0.4);
    padding: 2px 10px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
  }}
  .pill-alert {{
    background: rgba(239, 68, 68, 0.2);
    color: #fca5a5;
    border: 1px solid rgba(239, 68, 68, 0.6);
    padding: 2px 10px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
  }}
  .tb-controls {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}
  .sz-tabs {{
    display: inline-flex;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 3px;
    gap: 3px;
  }}
  .sz-tab {{
    background: transparent;
    border: none;
    color: var(--muted);
    font-family: var(--font-ui);
    font-size: 12px;
    font-weight: 600;
    padding: 6px 10px;
    border-radius: 7px;
    cursor: pointer;
    transition: all 0.15s;
  }}
  .sz-tab.active {{ background: var(--gold); color: #111; }}
  .btn-export {{
    background: linear-gradient(135deg, #f5b841 0%, #d97706 100%);
    color: #111827;
    border: none;
    border-radius: 9px;
    padding: 8px 14px;
    font-family: var(--font-ui);
    font-size: 13px;
    font-weight: 700;
    cursor: pointer;
  }}
  .btn-export:hover {{ filter: brightness(1.06); }}

  .container {{ max-width: 1280px; margin: 0 auto; padding: 22px 24px 0; }}
  .section-title {{
    font-family: var(--font-display);
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 0.6px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 12px;
  }}
  .cast-strip {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
    gap: 12px;
    margin-bottom: 28px;
  }}
  .cast-card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 10px;
    display: flex;
    gap: 12px;
    align-items: center;
  }}
  .cast-card-hero {{ border-color: rgba(245, 184, 65, 0.55); background: linear-gradient(145deg, rgba(245,184,65,0.08), var(--surface)); }}
  .cast-card-alert {{ border-color: rgba(239, 68, 68, 0.85); background: rgba(239, 68, 68, 0.10); }}
  .cast-card img {{
    width: 64px;
    height: 64px;
    object-fit: cover;
    border-radius: 8px;
    background: #fff;
    flex-shrink: 0;
  }}
  .cast-meta {{ min-width: 0; flex: 1; }}
  .cast-top-row {{ display: flex; justify-content: space-between; align-items: center; gap: 6px; margin-bottom: 2px; }}
  .unit-code {{ font-size: 11px; font-weight: 700; color: var(--muted); }}
  .role-chip {{ font-size: 10px; font-weight: 700; padding: 1px 7px; border-radius: 999px; }}
  .role-hero {{ background: rgba(245, 184, 65, 0.22); color: var(--gold); }}
  .role-support {{ background: rgba(56, 189, 248, 0.18); color: var(--cyan); }}
  .role-alert {{ background: rgba(239, 68, 68, 0.3); color: #fecaca; }}
  .cast-name {{ font-weight: 700; font-size: 14px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .cast-sub {{ font-size: 12px; color: var(--muted); }}
  .cast-scenes {{ font-size: 12px; color: #cbd5e1; margin-top: 2px; }}
  .cast-warn {{ font-size: 11px; font-weight: 700; color: #fca5a5; margin-top: 3px; }}

  .scenes-list {{ display: flex; flex-direction: column; gap: 22px; }}
  .scene-card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 20px;
    display: grid;
    grid-template-columns: 282px 1fr;
    gap: 24px;
    align-items: start;
  }}
  .scene-card-alert {{ border-color: rgba(239, 68, 68, 0.85); box-shadow: 0 0 0 1px rgba(239, 68, 68, 0.3); }}
  .scene-card.is-approved {{ border-color: rgba(16, 185, 129, 0.55); }}
  .scene-card.is-changes {{ border-color: rgba(245, 158, 11, 0.75); }}

  /* 1:4 Scaled 1080x1920 Phone Mockup = 270 x 480 px */
  .phone-col {{ display: flex; flex-direction: column; align-items: center; gap: 8px; }}
  .phone-frame {{
    position: relative;
    width: 270px;
    height: 480px;
    border-radius: 18px;
    overflow: hidden;
    background: radial-gradient(circle at 50% 48%, #262c3a 0%, #10131a 72%, #080a0e 100%);
    border: 2px solid rgba(255, 255, 255, 0.16);
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.55);
  }}
  .phone-bg {{
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px),
      linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);
    background-size: 22px 22px;
    pointer-events: none;
  }}
  .phone-keyframe {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    z-index: 1;
    pointer-events: none;
  }}
  /* Band 1: Y=290..465 => top=72.5px..116.25px, X=80..880 => left=20px, width=200px */
  .phone-upper {{
    position: absolute;
    top: 72.5px;
    left: 20px;
    width: 200px;
    z-index: 4;
    pointer-events: none;
  }}
  .phone-upper-title {{
    font-family: var(--font-display);
    font-size: 16px;
    font-weight: 800;
    line-height: 1.15;
    color: #ffffff;
    text-shadow: 0 2px 8px rgba(0, 0, 0, 0.95), 0 1px 2px rgba(0, 0, 0, 0.95);
  }}
  .hl-gold {{ color: var(--gold); }}
  .phone-upper-sub {{
    margin-top: 3px;
    font-size: 8.5px;
    font-weight: 600;
    color: #cbd5e1;
    text-shadow: 0 1px 4px rgba(0, 0, 0, 0.9);
  }}

  /* Band 2: Y=470..1080 => top=117.5px, height=152.5px */
  .phone-stage {{
    position: absolute;
    top: 117.5px;
    left: 14px;
    right: 48px;
    height: 152.5px;
    z-index: 2;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 6px;
  }}
  .mini-fig {{
    position: relative;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex: 1;
    min-width: 0;
  }}
  .stage-solo .mini-fig img {{
    max-height: 136px;
    max-width: 170px;
    object-fit: contain;
    border-radius: 10px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.45);
    background: #fff;
  }}
  .stage-multi .mini-fig img {{
    max-height: 106px;
    max-width: 100%;
    object-fit: contain;
    border-radius: 8px;
    box-shadow: 0 6px 14px rgba(0,0,0,0.45);
    background: #fff;
  }}
  .mini-tag {{
    position: absolute;
    bottom: 2px;
    left: 50%;
    transform: translateX(-50%);
    background: rgba(11, 14, 20, 0.85);
    border: 1px solid rgba(255, 255, 255, 0.22);
    color: #f8fafc;
    font-size: 8px;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 4px;
    white-space: nowrap;
  }}

  /* Band 3: Y=1090..1330 => top=274px..332.5px, X=80..880 => left=20px, width=200px */
  .phone-lower {{
    position: absolute;
    top: 274px;
    left: 20px;
    width: 200px;
    max-height: 58.5px;
    z-index: 4;
  }}
  .phone-lower-pill {{
    background: rgba(10, 12, 16, 0.68);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 9px;
    padding: 6px 9px;
    display: flex;
    flex-direction: column;
    gap: 2px;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.45);
  }}
  .phone-lower-tag {{
    display: inline-block;
    align-self: flex-start;
    font-size: 8px;
    font-weight: 800;
    letter-spacing: 0.5px;
    color: #111827;
    background: var(--gold);
    padding: 0 5px;
    border-radius: 4px;
  }}
  .phone-lower-text {{
    font-size: 9.5px;
    font-weight: 600;
    line-height: 1.28;
    color: #f8fafc;
  }}
  .phone-scale-note {{ font-size: 11px; color: var(--muted); text-align: center; }}

  /* Safe-Zone Overlay Layers (1:4 scale) */
  .sz-overlay {{ position: absolute; inset: 0; z-index: 6; pointer-events: none; transition: opacity 0.15s; }}
  body[data-sz="off"] .sz-overlay {{ opacity: 0; }}
  .sz-top, .sz-bottom, .sz-left, .sz-right {{
    position: absolute;
    background: repeating-linear-gradient(
      -45deg,
      rgba(239, 68, 68, 0.24),
      rgba(239, 68, 68, 0.24) 4px,
      rgba(239, 68, 68, 0.10) 4px,
      rgba(239, 68, 68, 0.10) 8px
    );
  }}
  /* Default Universal: Top 288px=72px, Bottom 580px (1340..1920)=145px, Left 80px=20px, Right 200px=50px */
  .sz-top {{ top: 0; left: 0; right: 0; height: 72px; border-bottom: 1.5px dashed rgba(248, 113, 113, 0.85); display: flex; align-items: flex-end; justify-content: center; padding-bottom: 3px; }}
  .sz-bottom {{ bottom: 0; left: 0; right: 0; height: 145px; border-top: 1.5px dashed rgba(248, 113, 113, 0.85); display: flex; align-items: flex-start; justify-content: center; padding-top: 4px; }}
  .sz-left {{ top: 72px; bottom: 145px; left: 0; width: 20px; border-right: 1px dashed rgba(248, 113, 113, 0.55); }}
  .sz-right {{ top: 72px; bottom: 145px; right: 0; width: 50px; border-left: 1.5px dashed rgba(248, 113, 113, 0.85); display: flex; align-items: flex-end; justify-content: center; padding-bottom: 10px; }}
  .mock-icons {{ display: flex; flex-direction: column; gap: 10px; font-size: 11px; color: rgba(255, 255, 255, 0.72); text-align: center; }}
  .sz-lbl {{ font-size: 7.5px; font-weight: 700; color: #fecaca; letter-spacing: 0.4px; text-shadow: 0 1px 2px #000; }}

  .sz-ig-crop-top, .sz-ig-crop-bot {{
    position: absolute;
    left: 0; right: 0;
    border-color: rgba(56, 189, 248, 0.85);
    display: none;
    justify-content: center;
    font-size: 7px;
    font-weight: 700;
    color: #7dd3fc;
  }}
  .sz-ig-crop-top {{ top: 0; height: 71.25px; border-bottom: 1.5px dotted rgba(56, 189, 248, 0.9); align-items: flex-end; padding-bottom: 2px; }}
  .sz-ig-crop-bot {{ bottom: 0; height: 71.25px; border-top: 1.5px dotted rgba(56, 189, 248, 0.9); align-items: flex-start; padding-top: 2px; }}

  .sz-band1-guide, .sz-band3-guide {{
    position: absolute;
    left: 20px;
    width: 200px;
    border: 1px dashed rgba(16, 185, 129, 0.55);
    pointer-events: none;
  }}
  .sz-band1-guide {{ top: 72.5px; height: 43.75px; }}
  .sz-band3-guide {{ top: 272.5px; height: 60px; }}
  .sz-band1-guide span, .sz-band3-guide span {{
    position: absolute;
    right: 2px;
    background: rgba(11, 14, 20, 0.88);
    padding: 0 4px;
    border-radius: 3px;
    font-size: 6.5px;
    font-weight: 700;
    color: rgba(110, 231, 183, 0.92);
    line-height: 1.3;
  }}
  .sz-band1-guide span {{ top: -9px; }}
  .sz-band3-guide span {{ bottom: -9px; }}

  /* Platform-Specific Mode Adjustments */
  body[data-sz="ig"] .sz-top {{ height: 67.25px; }}
  body[data-sz="ig"] .sz-bottom {{ height: 112px; }}
  body[data-sz="ig"] .sz-left {{ width: 16.25px; top: 67.25px; bottom: 112px; }}
  body[data-sz="ig"] .sz-right {{ width: 30px; top: 67.25px; bottom: 112px; }}
  body[data-sz="ig"] .sz-ig-crop-top, body[data-sz="ig"] .sz-ig-crop-bot {{ display: flex; }}

  body[data-sz="tiktok"] .sz-top {{ height: 60px; }}
  body[data-sz="tiktok"] .sz-bottom {{ height: 132px; }}
  body[data-sz="tiktok"] .sz-left {{ width: 20px; top: 60px; bottom: 132px; }}
  body[data-sz="tiktok"] .sz-right {{ width: 38px; top: 60px; bottom: 132px; }}

  body[data-sz="yt"] .sz-top {{ height: 72px; }}
  body[data-sz="yt"] .sz-bottom {{ height: 120px; }}
  body[data-sz="yt"] .sz-left {{ width: 12px; top: 72px; bottom: 120px; }}
  body[data-sz="yt"] .sz-right {{ width: 48px; top: 72px; bottom: 120px; }}

  /* Right Column Details */
  .detail-col {{ display: flex; flex-direction: column; gap: 12px; min-width: 0; }}
  .scene-head {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; }}
  .scene-title-group {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .scene-id {{ font-family: var(--font-display); font-size: 18px; font-weight: 800; color: var(--gold); }}
  .scene-time {{ background: var(--surface-2); border: 1px solid var(--border); padding: 2px 8px; border-radius: 6px; font-size: 12px; font-weight: 600; color: #cbd5e1; }}
  .scene-beat {{ font-family: var(--font-display); font-size: 16px; font-weight: 700; }}
  .focus-badge {{ font-size: 11px; font-weight: 700; padding: 3px 10px; border-radius: 999px; }}
  .focus-solo {{ background: rgba(16, 185, 129, 0.16); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.4); }}
  .focus-multi {{ background: rgba(56, 189, 248, 0.16); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.4); }}
  .focus-alert {{ background: rgba(239, 68, 68, 0.25); color: #fecaca; border: 1px solid rgba(239, 68, 68, 0.7); }}

  .scene-alert-box {{
    background: rgba(239, 68, 68, 0.18);
    border: 1px solid rgba(239, 68, 68, 0.7);
    border-radius: 10px;
    padding: 10px 12px;
    font-size: 13px;
    font-weight: 700;
    color: #fecaca;
  }}

  .detail-block {{ display: flex; flex-direction: column; gap: 6px; }}
  .block-label {{ font-size: 11px; font-weight: 700; letter-spacing: 0.7px; color: var(--muted); }}
  .cast-pills-row {{ display: flex; flex-wrap: wrap; gap: 8px; }}
  .cpill {{
    display: flex;
    align-items: center;
    gap: 8px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 6px 10px;
  }}
  .cpill-hero {{ border-color: rgba(245, 184, 65, 0.55); }}
  .cpill-team {{ border-color: rgba(56, 189, 248, 0.45); }}
  .cpill-alert {{ border-color: rgba(239, 68, 68, 0.85); background: rgba(239, 68, 68, 0.16); }}
  .cpill img {{ width: 34px; height: 34px; object-fit: cover; border-radius: 6px; background: #fff; }}
  .cpill-name {{ font-size: 12.5px; font-weight: 700; }}
  .cpill-sub {{ font-size: 11px; color: var(--muted); }}
  .cpill-alert .cpill-sub {{ color: #fca5a5; font-weight: 700; }}

  .vo-box, .copy-box, .visual-box {{
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 12px;
    font-size: 13.5px;
  }}
  .vo-main {{ font-weight: 500; color: #f8fafc; }}
  .vo-phonetic {{ margin-top: 6px; font-size: 12px; color: var(--muted); border-top: 1px dashed rgba(255,255,255,0.1); padding-top: 6px; }}
  .detail-grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}

  .review-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 10px;
    padding-top: 8px;
    border-top: 1px solid var(--border);
  }}
  .review-btns {{ display: flex; gap: 6px; }}
  .btn-rev {{
    background: var(--surface-2);
    border: 1px solid var(--border);
    color: var(--muted);
    font-family: var(--font-ui);
    font-size: 12px;
    font-weight: 600;
    padding: 6px 12px;
    border-radius: 8px;
    cursor: pointer;
  }}
  .scene-card.is-approved .btn-approve {{ background: rgba(16, 185, 129, 0.22); border-color: var(--green); color: #6ee7b7; }}
  .scene-card.is-changes .btn-flag {{ background: rgba(245, 158, 11, 0.22); border-color: var(--gold); color: var(--gold); }}
  .review-note {{
    flex: 1;
    min-width: 220px;
    background: #0f131b;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 7px 10px;
    color: var(--text);
    font-family: var(--font-ui);
    font-size: 12.5px;
  }}
  .toast {{
    position: fixed;
    bottom: 20px;
    right: 20px;
    background: #10b981;
    color: #06281e;
    font-weight: 700;
    font-size: 13px;
    padding: 10px 16px;
    border-radius: 10px;
    display: none;
    z-index: 99;
    box-shadow: 0 10px 24px rgba(0, 0, 0, 0.5);
  }}
  @media (max-width: 860px) {{
    .scene-card {{ grid-template-columns: 1fr; }}
    .detail-grid-2 {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body data-sz="universal">
  <header class="toolbar">
    <div class="tb-left">
      <div class="tb-title-row">
        <span class="ep-pill">{html.escape(ep_code)} · HITL GATE 2</span>
        <h1>{html.escape(ep_title)}</h1>
      </div>
      <div class="tb-sub">
        <span>Hero: <b>{html.escape(hero_id)} {html.escape(hero_name)}</b></span>
        <span>Runtime: <b>{html.escape(target_runtime)}</b></span>
        <span>Hook: <b>{html.escape(hook_pattern)}</b></span>
        <span class="{audit_badge_cls}">{html.escape(audit_badge_text)}</span>
      </div>
    </div>
    <div class="tb-controls">
      <div class="sz-tabs" role="group" aria-label="Platform Safe-Zone Overlay">
        <button type="button" class="sz-tab active" data-mode="universal" onclick="setSafeZone('universal', this)">Universal All-3</button>
        <button type="button" class="sz-tab" data-mode="ig" onclick="setSafeZone('ig', this)">IG Reels + 4:5</button>
        <button type="button" class="sz-tab" data-mode="tiktok" onclick="setSafeZone('tiktok', this)">TikTok</button>
        <button type="button" class="sz-tab" data-mode="yt" onclick="setSafeZone('yt', this)">YT Shorts</button>
        <button type="button" class="sz-tab" data-mode="off" onclick="setSafeZone('off', this)">Clean</button>
      </div>
      <button type="button" class="btn-export" onclick="copyReviewFeedback()">Copy Review Feedback</button>
    </div>
  </header>

  <main class="container">
    <section>
      <div class="section-title">Episode Miniature Cast Audit ({summary['unique_units']} Units Total)</div>
      <div class="cast-strip">
        {''.join(cast_cards_html)}
      </div>
    </section>

    <section>
      <div class="section-title">Scene-by-Scene 9:16 Safe-Zone &amp; Cast Storyline ({summary['total_scenes']} Scenes)</div>
      <div class="scenes-list">
        {''.join(scene_cards_html)}
      </div>
    </section>
  </main>

  <div id="toast" class="toast">Copied Markdown review feedback!</div>

<script>
  const STORAGE_KEY = {json.dumps(storage_key)};
  const EP_CODE = {json.dumps(ep_code)};

  function loadState() {{
    try {{
      return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{{}}');
    }} catch (_) {{
      return {{}};
    }}
  }}

  function saveState(state) {{
    try {{
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    }} catch (_) {{}}
  }}

  function applyCardState(card, data) {{
    card.classList.remove('is-approved', 'is-changes');
    if (data.status === 'approved') card.classList.add('is-approved');
    if (data.status === 'changes') card.classList.add('is-changes');
    const inp = card.querySelector('.review-note');
    if (inp && typeof data.note === 'string') inp.value = data.note;
  }}

  function setSceneStatus(sceneId, status) {{
    const state = loadState();
    state[sceneId] = state[sceneId] || {{}};
    state[sceneId].status = state[sceneId].status === status ? '' : status;
    saveState(state);
    const card = document.querySelector(`.scene-card[data-scene-id="${{sceneId}}"]`);
    if (card) applyCardState(card, state[sceneId]);
  }}

  function setSceneNote(sceneId, note) {{
    const state = loadState();
    state[sceneId] = state[sceneId] || {{}};
    state[sceneId].note = note;
    saveState(state);
  }}

  function setSafeZone(mode, btn) {{
    document.body.setAttribute('data-sz', mode);
    document.querySelectorAll('.sz-tab').forEach(b => b.classList.remove('active'));
    if (btn) btn.classList.add('active');
  }}

  function showToast(msg) {{
    const t = document.getElementById('toast');
    t.textContent = msg;
    t.style.display = 'block';
    clearTimeout(window.__toastTimer);
    window.__toastTimer = setTimeout(() => {{ t.style.display = 'none'; }}, 2400);
  }}

  function copyReviewFeedback() {{
    const state = loadState();
    const lines = [`### Storyline Review Feedback — ${{EP_CODE}}`];
    document.querySelectorAll('.scene-card').forEach(card => {{
      const id = card.getAttribute('data-scene-id');
      const entry = state[id] || {{}};
      const st = entry.status === 'approved' ? 'APPROVED' : (entry.status === 'changes' ? 'NEEDS CHANGE' : 'PENDING');
      const note = (entry.note || '').trim();
      lines.push(`- **${{id}}** [${{st}}]${{note ? ': ' + note : ''}}`);
    }});
    const text = lines.join('\\n');
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).then(() => showToast('Copied Markdown review feedback!'));
    }} else {{
      window.prompt('Copy review feedback:', text);
    }}
  }}

  (function init() {{
    const state = loadState();
    document.querySelectorAll('.scene-card').forEach(card => {{
      const id = card.getAttribute('data-scene-id');
      if (state[id]) applyCardState(card, state[id]);
    }});
  }})();
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build an interactive HTML Storyline & Safe-Zone Review Board for Gate 2."
    )
    parser.add_argument("--input", required=True, help="Path to storyline JSON file.")
    parser.add_argument("--output", required=True, help="Path to output HTML file.")
    parser.add_argument("--root", default=".", help="Workspace root directory (default: .).")
    parser.add_argument(
        "--embed-images",
        action="store_true",
        help="Embed miniature reference images as base64 data URIs for standalone sharing.",
    )
    args = parser.parse_args()

    root_dir = Path(args.root).resolve()
    input_path = Path(args.input)
    if not input_path.is_absolute():
        input_path = (root_dir / input_path).resolve()
    output_path = Path(args.output)
    if not output_path.is_absolute():
        output_path = (root_dir / output_path).resolve()

    db_path = root_dir / "database" / "master_database.json"
    db = load_json(db_path)
    storyline = load_json(input_path)
    unit_index = build_unit_index(db)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    audited_scenes, episode_cast, summary = audit_storyline(
        storyline=storyline,
        unit_index=unit_index,
        root_dir=root_dir,
        output_dir=output_path.parent,
        embed_images=args.embed_images,
    )
    html_out = render_html(storyline, unit_index, audited_scenes, episode_cast, summary)
    output_path.write_text(html_out, encoding="utf-8")

    print(f"Generated Storyline Review HTML: {output_path}")
    print(
        f"Cast Audit: {summary['unique_units']} unique units across {summary['total_scenes']} scenes | "
        f"Unmentioned alerts: {summary['unmentioned_alerts']} | Role conflicts: {summary['role_conflicts']}"
    )


if __name__ == "__main__":
    main()
