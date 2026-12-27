"""
3-Layer Automated Thai TTS Audio QA (`thai-voiceover-director-qa`).
Layer 1: FFmpeg volumedetect + silencedetect + speaking-rate (chars/sec)
Layer 2 & 3: Gemini Multimodal Audio Judge (back-transcription + 5-axis rubric)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import wave
from pathlib import Path
from typing import Any

import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

RUBRIC_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "back_transcription": {"type": "string"},
        "pacing_clarity": {"type": "integer", "minimum": 1, "maximum": 5},
        "pause_naturalness": {"type": "integer", "minimum": 1, "maximum": 5},
        "emotion_contrast": {"type": "integer", "minimum": 1, "maximum": 5},
        "thai_eng_pronunciation": {"type": "integer", "minimum": 1, "maximum": 5},
        "non_robotic_flow": {"type": "integer", "minimum": 1, "maximum": 5},
        "verdict": {"type": "string", "enum": ["PASS", "RE-ROLL"]},
        "fix_suggestion": {"type": "string"},
    },
    "required": [
        "back_transcription",
        "pacing_clarity",
        "pause_naturalness",
        "emotion_contrast",
        "thai_eng_pronunciation",
        "non_robotic_flow",
        "verdict",
        "fix_suggestion",
    ],
}


def configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def load_api_key(env_path: Path) -> str | None:
    env_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if env_key:
        return env_key
    if not env_path.exists():
        return None
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        if key.strip() == "GEMINI_API_KEY":
            cleaned = value.strip()
            if len(cleaned) >= 2 and cleaned[0] == cleaned[-1] and cleaned[0] in ('"', "'"):
                cleaned = cleaned[1:-1]
            return cleaned.strip() or None
    return None


def strip_tags(text: str) -> str:
    cleaned = re.sub(r"<[^>]+>", " ", text)
    cleaned = re.sub(r"\[[^\]]+\]", " ", cleaned)
    return cleaned


def get_scene_script_and_styles(sc: dict[str, Any]) -> tuple[str, list[dict[str, str]]]:
    segs = sc.get("vo_segments")
    if segs:
        joined = " ".join(str(s.get("text", "")).strip() for s in segs)
        styles = [
            {
                "style": str(s.get("style", "")),
                "text": strip_tags(str(s.get("text", ""))).strip(),
            }
            for s in segs
        ]
        return strip_tags(joined).strip(), styles
    txt = strip_tags(str(sc.get("vo_thai", ""))).strip()
    return txt, [{"style": str(sc.get("vo_style", "default")), "text": txt}]


def inspect_wav_metrics(wav_path: Path, spoken_text: str) -> dict[str, Any]:
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        frames = wf.getnframes()
        dur = frames / float(sr) if sr else 0.0

    p_vol = subprocess.run(
        [FFMPEG, "-i", str(wav_path), "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    mean_m = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", p_vol.stderr)
    max_m = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", p_vol.stderr)
    mean_db = float(mean_m.group(1)) if mean_m else None
    max_db = float(max_m.group(1)) if max_m else None

    p_sil = subprocess.run(
        [FFMPEG, "-i", str(wav_path), "-af", "silencedetect=noise=-32dB:d=0.10", "-f", "null", "-"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    raw_pauses = re.findall(r"silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)", p_sil.stderr)
    pause_durs = [float(d) for _, d in raw_pauses]
    non_space_chars = len(re.sub(r"\s+", "", spoken_text))
    chars_per_sec = round(non_space_chars / dur, 2) if dur > 0 else 0.0

    blockers: list[str] = []
    warnings: list[str] = []
    if dur <= 0.3:
        blockers.append("Audio duration <= 0.3s")
    if max_db is not None and max_db >= -0.3:
        blockers.append(f"Clipping risk (max_volume={max_db} dB)")
    if mean_db is not None and (mean_db < -24.0 or mean_db > -8.0):
        warnings.append(f"mean_volume={mean_db} dB outside [-24, -8]")
    if pause_durs and max(pause_durs) > 0.90:
        warnings.append(f"Dead air pause {max(pause_durs):.2f}s > 0.90s")
    if chars_per_sec > 15.0:
        warnings.append(f"Fast speech rate ({chars_per_sec} chars/s > 15.0)")

    return {
        "sample_rate": sr,
        "channels": ch,
        "duration_s": round(dur, 2),
        "chars_per_sec": chars_per_sec,
        "pause_count": len(pause_durs),
        "max_pause_s": round(max(pause_durs), 2) if pause_durs else 0.0,
        "mean_volume_db": mean_db,
        "max_volume_db": max_db,
        "blockers": blockers,
        "warnings": warnings,
    }


def judge_audio_with_gemini(
    client: Any,
    model_id: str,
    wav_path: Path,
    scene_id: str,
    expected_text: str,
    directed_segments: list[dict[str, str]],
) -> dict[str, Any]:
    prompt = (
        f"You are a strict Thai Voiceover Director & Audio QA Judge reviewing scene {scene_id} "
        "of a Thai Gundam Assemble short-form video.\n"
        f"Expected Thai script:\n{expected_text}\n\n"
        f"Directed segments & intended styles:\n{json.dumps(directed_segments, ensure_ascii=False, indent=2)}\n\n"
        "Listen carefully to the uploaded WAV audio and evaluate on 1-5 scale (5=best, 1=poor):\n"
        "1. pacing_clarity: Can a viewer easily catch every number, stat, and Thai phrase without feeling rushed?\n"
        "2. pause_naturalness: Do breath pauses align naturally with Thai clauses/topics (not mid-compound-word, not missing)?\n"
        "3. emotion_contrast: Does the voice clearly shift tone/energy to match the directed segment styles (calm vs excited vs firm warning)?\n"
        "4. thai_eng_pronunciation: Are Thai lexical tones accurate and English Gundam/card terms intelligible?\n"
        "5. non_robotic_flow: Does it sound like an authentic human Thai gamer/reviewer rather than a flat metronome?\n\n"
        "Set verdict='RE-ROLL' if any score <= 3 or if any key word/number is clipped, mispronounced badly, or rushed. "
        "Otherwise set verdict='PASS'. Keep fix_suggestion concise and actionable (or 'None' if PASS)."
    )

    print(f"  Uploading {wav_path.name}...", flush=True)
    uploaded = client.files.upload(file=str(wav_path))
    try:
        models_to_try = [model_id]
        if model_id != "gemini-2.5-flash":
            models_to_try.append("gemini-2.5-flash")
        last_exc: Exception | None = None
        for m in models_to_try:
            try:
                print(f"  Judging {scene_id} with {m}...", flush=True)
                interaction = client.interactions.create(
                    model=m,
                    input=[
                        {
                            "type": "audio",
                            "uri": uploaded.uri,
                            "mime_type": uploaded.mime_type or "audio/wav",
                        },
                        {"type": "text", "text": prompt},
                    ],
                    response_format={
                        "type": "text",
                        "mime_type": "application/json",
                        "schema": RUBRIC_SCHEMA,
                    },
                )
                result = json.loads(interaction.output_text)
                result["judge_model"] = m
                print(f"  Done {scene_id} ({m}): {result['verdict']}", flush=True)
                return result
            except Exception as exc:
                print(f"  Model {m} failed on {scene_id}: {exc}", flush=True)
                last_exc = exc
        raise RuntimeError(f"Gemini audio judge failed: {last_exc}")
    finally:
        try:
            client.files.delete(name=uploaded.name)
        except Exception:
            pass


def main() -> int:
    configure_stdio()
    parser = argparse.ArgumentParser(description="Run 3-Layer Automated Thai TTS Audio QA.")
    parser.add_argument("--storyline", required=True, help="Path to storyline JSON.")
    parser.add_argument("--audio-dir", required=True, help="Directory containing trimmed scene WAV files.")
    parser.add_argument("--pattern", default="v4_{sid}_trim.wav", help="Filename pattern using {sid} (lowercase).")
    parser.add_argument("--scene", help="Optional single scene ID (e.g., s01).")
    parser.add_argument("--model", default="gemini-2.5-flash", help="Gemini multimodal judge model.")
    parser.add_argument("--skip-llm", action="store_true", help="Run Layer 1 FFmpeg checks only.")
    parser.add_argument("--json-out", help="Optional output JSON report path.")
    args = parser.parse_args()

    storyline_path = Path(args.storyline).resolve()
    audio_dir = Path(args.audio_dir).resolve()
    storyline = json.loads(storyline_path.read_text(encoding="utf-8"))

    client = None
    if not args.skip_llm:
        from google import genai

        root_env = storyline_path.parent.parent.parent.parent / ".env"
        api_key = load_api_key(root_env) or load_api_key(Path(".env"))
        if not api_key:
            print("ERROR: GEMINI_API_KEY not found (pass --skip-llm for Layer 1 only).", file=sys.stderr)
            return 1
        client = genai.Client(api_key=api_key)

    report: list[dict[str, Any]] = []
    any_blocker = False

    for sc in storyline.get("scenes", []):
        sid = str(sc["id"]).lower()
        if args.scene and sid != args.scene.lower():
            continue
        wav_path = audio_dir / args.pattern.format(sid=sid)
        if not wav_path.exists():
            print(f"MISSING  {sid.upper()}: {wav_path}")
            any_blocker = True
            report.append({"scene": sid.upper(), "verdict": "RE-ROLL", "error": f"Missing {wav_path}"})
            continue

        expected_text, directed_segments = get_scene_script_and_styles(sc)
        l1 = inspect_wav_metrics(wav_path, expected_text)
        if l1["blockers"]:
            any_blocker = True

        entry: dict[str, Any] = {"scene": sid.upper(), "file": wav_path.name, "layer1": l1}
        if client is not None:
            judge = judge_audio_with_gemini(client, args.model, wav_path, sid.upper(), expected_text, directed_segments)
            entry["judge"] = judge
            min_score = min(
                judge["pacing_clarity"],
                judge["pause_naturalness"],
                judge["emotion_contrast"],
                judge["thai_eng_pronunciation"],
                judge["non_robotic_flow"],
            )
            if judge["verdict"] != "PASS" or min_score < 4 or l1["blockers"]:
                any_blocker = True
                entry["final_verdict"] = "RE-ROLL"
            else:
                entry["final_verdict"] = "PASS"
        else:
            entry["final_verdict"] = "RE-ROLL" if l1["blockers"] else "PASS"

        report.append(entry)

    print("\n=== THAI VOICEOVER 3-LAYER AUDIO QA ===")
    for r in report:
        l1 = r.get("layer1", {})
        j = r.get("judge", {})
        if j:
            print(
                f"{r['scene']} | {r['final_verdict']} | {l1['duration_s']}s ({l1['chars_per_sec']} ch/s, "
                f"{l1['pause_count']} pauses, mean {l1['mean_volume_db']}dB) | "
                f"Scores[Pace:{j['pacing_clarity']} Pause:{j['pause_naturalness']} "
                f"Emo:{j['emotion_contrast']} Pron:{j['thai_eng_pronunciation']} Flow:{j['non_robotic_flow']}] | "
                f"Fix: {j['fix_suggestion']}"
            )
            print(f"    Heard: {j['back_transcription']}")
        else:
            print(
                f"{r['scene']} | {r['final_verdict']} | {l1.get('duration_s')}s ({l1.get('chars_per_sec')} ch/s, "
                f"{l1.get('pause_count')} pauses, mean {l1.get('mean_volume_db')}dB) | "
                f"Warn: {l1.get('warnings')} | Block: {l1.get('blockers')}"
            )

    if args.json_out:
        out_p = Path(args.json_out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    return 2 if any_blocker else 0


if __name__ == "__main__":
    raise SystemExit(main())
