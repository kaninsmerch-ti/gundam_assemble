"""
Generate EP 05 Thai TTS audio via Gemini 3.8 Flash TTS (Fenrir) in 2 batched requests
(Batch 1: S01-S03, Batch 2: S04-S06) per AGENTS.md Rule 3.7, split cleanly via FFmpeg
silencedetect, trim to 48kHz stereo .wav (atempo=1.050), and print pause timestamps.
Supports --scene sXX for targeted single-scene re-synthesis/trim.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time
import wave
from pathlib import Path

import imageio_ffmpeg

ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT_DIR / ".env"
STORYLINE_PATH = ROOT_DIR / "canva" / "Gundam Assemble" / "EP05" / "ep05-storyline.json"
AUDIO_DIR = ROOT_DIR / "assets" / "audio" / "ep05_fenrir_scenes"
RAW_DIR = AUDIO_DIR / "raw"
TRIM_DIR = AUDIO_DIR / "trimmed"

MODEL_ID = "gemini-3.8-flash-tts"
VOICE = "Fenrir"
STYLE = (
    "High-energy Thai gamer and Gunpla builder sharing an exciting discovery with a friend. "
    "Punchy, lively, natural Thai cadence."
)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

BATCHES = [
    ("batch1", ["s01", "s02", "s03"]),
    ("batch2", ["s04", "s05", "s06"]),
]


def configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def load_api_key() -> str | None:
    env_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if env_key:
        return env_key
    if not ENV_PATH.exists():
        return None
    for raw_line in ENV_PATH.read_text(encoding="utf-8").splitlines():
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


def clean_vo_for_tts(text: str) -> str:
    return (
        text.replace(" → ", ", ")
        .replace(" +2", " บวก 2")
        .replace(" +1", " บวก 1")
        .replace(" +3", " บวก 3")
        .replace(" +4", " บวก 4")
        .replace(" — ", ", ")
    )


def inspect_wav(wav_path: Path) -> tuple[int, int, float, int]:
    size_bytes = wav_path.stat().st_size
    with wave.open(str(wav_path), "rb") as wf:
        sample_rate = wf.getframerate()
        channels = wf.getnchannels()
        frames = wf.getnframes()
        duration = frames / float(sample_rate) if sample_rate else 0.0
    return sample_rate, channels, duration, size_bytes


def scene_segments(sc: dict) -> list[tuple[str, str]]:
    vo_segs = sc.get("vo_segments")
    if vo_segs:
        return [
            (clean_vo_for_tts(str(seg["text"])), str(seg.get("style", STYLE)))
            for seg in vo_segs
        ]
    return [(clean_vo_for_tts(str(sc["vo_thai"])), str(sc.get("vo_style", STYLE)))]


def synthesize_request(client, content_items: list[dict], out_path: Path) -> None:
    for attempt in range(1, 4):
        try:
            interaction = client.interactions.create(
                model=MODEL_ID,
                input=[{"type": "user_input", "content": content_items}],
                response_format={"type": "audio"},
                generation_config={"speech_config": [{"voice": VOICE}]},
            )
            output_audio = getattr(interaction, "output_audio", None)
            data = getattr(output_audio, "data", None) if output_audio else None
            if not data:
                raise RuntimeError(f"Empty audio payload for {out_path.name}")
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_bytes(base64.b64decode(data))
            sr, ch, dur, sz = inspect_wav(out_path)
            print(f"RAW OK  {out_path.name} | {sr}Hz ch={ch} | {dur:.2f}s | {sz:,} bytes")
            return
        except Exception as exc:
            print(f"Attempt {attempt}/3 failed for {out_path.name}: {exc}")
            if attempt == 3:
                raise
            time.sleep(3)


def detect_silences(wav_path: Path, noise_db: str = "-38dB", min_dur: float = 0.20) -> list[tuple[float, float, float]]:
    p = subprocess.run(
        [FFMPEG, "-i", str(wav_path), "-af", f"silencedetect=noise={noise_db}:d={min_dur}", "-f", "null", "-"],
        capture_output=True,
        text=True,
    )
    results = []
    cur_start = None
    for line in p.stderr.splitlines():
        m_s = re.search(r"silence_start:\s*([\d.]+)", line)
        if m_s:
            cur_start = float(m_s.group(1))
        m_e = re.search(r"silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)", line)
        if m_e:
            end_t = float(m_e.group(1))
            dur = float(m_e.group(2))
            start_t = cur_start if cur_start is not None else max(0.0, end_t - dur)
            results.append((start_t, end_t, dur))
            cur_start = None
    return results


def split_batch_wav(batch_wav: Path, sids: list[str], scenes_map: dict[str, dict]) -> None:
    sr, ch, total_dur, _ = inspect_wav(batch_wav)
    # Trim leading/trailing silence first into a temp normalized file so edge silences don't fool gap selection
    outer_trim = RAW_DIR / f"{batch_wav.stem}_outertrim.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-i", str(batch_wav),
            "-af", "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.45:stop_threshold=-45dB",
            str(outer_trim),
        ],
        capture_output=True, text=True, check=True,
    )
    # Re-do only leading/trailing trim properly (reverse trick) so inner <long pause> gaps are preserved!
    subprocess.run(
        [
            FFMPEG, "-y", "-i", str(batch_wav),
            "-af", (
                "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
                "areverse,"
                "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
                "areverse"
            ),
            str(outer_trim),
        ],
        capture_output=True, text=True, check=True,
    )
    _, _, trimmed_dur, _ = inspect_wav(outer_trim)

    # Estimate expected scene proportions by character count to pick the best silence near each boundary
    char_counts = []
    for sid in sids:
        txt = "".join(t for t, _ in scene_segments(scenes_map[sid]))
        txt = re.sub(r"<[^>]+>|\s+", "", txt)
        char_counts.append(max(1, len(txt)))
    total_chars = sum(char_counts)

    # Detect internal silences using -38dB / 0.25s; fall back to -32dB / 0.15s if needed
    silences = detect_silences(outer_trim, "-38dB", 0.25)
    # Filter out edge silences within 0.5s of start/end
    inner = [(s, e, d) for (s, e, d) in silences if s > 0.5 and e < trimmed_dur - 0.5]
    if len(inner) < len(sids) - 1:
        silences = detect_silences(outer_trim, "-32dB", 0.15)
        inner = [(s, e, d) for (s, e, d) in silences if s > 0.5 and e < trimmed_dur - 0.5]

    print(f"\nSplitting {batch_wav.name} (trimmed={trimmed_dur:.2f}s) | found {len(inner)} inner silences:")
    for s, e, d in sorted(inner, key=lambda x: -x[2])[:8]:
        print(f"  gap: {s:.2f}s -> {e:.2f}s (dur={d:.2f}s, mid={(s+e)/2:.2f}s)")

    if len(inner) < len(sids) - 1:
        raise RuntimeError(f"Not enough silence gaps ({len(inner)}) to split {sids} in {batch_wav.name}")

    # Pick the 2 longest gaps overall that are strictly ordered and give sane durations (within 0.45x..1.85x expected)
    n_cuts = len(sids) - 1
    expected_bounds = []
    acc = 0.0
    for i in range(n_cuts):
        acc += char_counts[i] / total_chars * trimmed_dur
        expected_bounds.append(acc)
    print(f"  expected boundaries (char-weighted): {[round(x, 2) for x in expected_bounds]}")

    # Score combinations of gaps: strongly reward long silence duration AND closeness to expected boundary
    from itertools import combinations
    best_combo = None
    best_score = -1e9
    for combo in combinations(inner, n_cuts):
        mids = [(s + e) / 2.0 for s, e, _ in combo]
        pts = [0.0] + mids + [trimmed_dur]
        seg_durs = [pts[i + 1] - pts[i] for i in range(len(sids))]
        if any(d < 2.2 or d > 20.0 for d in seg_durs):
            continue
        score = sum(d * 3.0 for _, _, d in combo)
        for m, exp in zip(mids, expected_bounds):
            score -= abs(m - exp) * 1.15
        if score > best_score:
            best_score = score
            best_combo = combo

    if best_combo is None:
        # Fallback: pick top longest
        best_combo = tuple(sorted(sorted(inner, key=lambda x: -x[2])[:n_cuts], key=lambda x: x[0]))

    cut_mids = [(s + e) / 2.0 for s, e, _ in best_combo]
    pts = [0.0] + cut_mids + [trimmed_dur]
    print(f"  CHOSEN cuts: {[(round(s,2), round(e,2), round(d,2)) for s,e,d in best_combo]}")

    for i, sid in enumerate(sids):
        t0, t1 = pts[i], pts[i + 1]
        out_path = RAW_DIR / f"ep05_{sid}.wav"
        subprocess.run(
            [
                FFMPEG, "-y", "-i", str(outer_trim),
                "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}",
                "-c:a", "pcm_s16le",
                str(out_path),
            ],
            capture_output=True, text=True, check=True,
        )
        _, _, sdur, sz = inspect_wav(out_path)
        print(f"  -> {out_path.name}: {t0:.2f}s..{t1:.2f}s ({sdur:.2f}s, {sz:,} bytes)")


def generate_tts(target_scene: str | None = None) -> None:
    from google import genai

    api_key = load_api_key()
    if not api_key:
        raise RuntimeError(f"GEMINI_API_KEY not found in environment or {ENV_PATH}")

    client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta", "timeout": 90000})
    data = json.loads(STORYLINE_PATH.read_text(encoding="utf-8"))
    scenes_map = {sc["id"].lower(): sc for sc in data["scenes"]}
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    if target_scene:
        sid = target_scene.lower()
        sc = scenes_map[sid]
        segs = scene_segments(sc)
        content_items = [
            {
                "type": "text",
                "text": text,
                "annotations": [{"type": "speech_metadata", "style": style}],
            }
            for text, style in segs
        ]
        raw_path = RAW_DIR / f"ep05_{sid}.wav"
        print(f"Single-scene synthesizing {sid.upper()} ({VOICE}, {len(segs)} segs)")
        synthesize_request(client, content_items, raw_path)
        return

    for bname, sids in BATCHES:
        content_items: list[dict] = []
        for idx, sid in enumerate(sids):
            if idx > 0:
                content_items.append(
                    {
                        "type": "text",
                        "text": "<long pause> <long pause>",
                        "annotations": [{"type": "speech_metadata", "style": "silent pause"}],
                    }
                )
            for text, style in scene_segments(scenes_map[sid]):
                content_items.append(
                    {
                        "type": "text",
                        "text": text,
                        "annotations": [{"type": "speech_metadata", "style": style}],
                    }
                )
        batch_wav = RAW_DIR / f"ep05_{bname}.wav"
        print(f"Synthesizing {bname.upper()} ({sids}, {VOICE}, {len(content_items)} items)...")
        synthesize_request(client, content_items, batch_wav)
        split_batch_wav(batch_wav, sids, scenes_map)


def trim_and_analyze(target_scene: str | None = None, tempo: float = 1.05) -> None:
    TRIM_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(STORYLINE_PATH.read_text(encoding="utf-8"))
    total_dur = 0.0
    af_filter = (
        "silenceremove=start_periods=1:start_threshold=-45dB:"
        "stop_periods=-1:stop_duration=0.45:stop_threshold=-45dB"
    )
    if abs(tempo - 1.0) > 0.001:
        af_filter += f",atempo={tempo:.3f}"

    for sc in data["scenes"]:
        sid = sc["id"].lower()
        if target_scene and sid != target_scene.lower():
            continue
        raw_path = RAW_DIR / f"ep05_{sid}.wav"
        trim_path = TRIM_DIR / f"ep05_{sid}_trim.wav"
        if not raw_path.exists():
            raise FileNotFoundError(f"Missing raw WAV: {raw_path}")

        subprocess.run(
            [
                FFMPEG, "-y", "-i", str(raw_path),
                "-af", af_filter,
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
                str(trim_path),
            ],
            capture_output=True, text=True, check=True,
        )

        sr, ch, dur, sz = inspect_wav(trim_path)
        total_dur += dur

        p_sil = subprocess.run(
            [FFMPEG, "-i", str(trim_path), "-af", "silencedetect=noise=-32dB:d=0.10", "-f", "null", "-"],
            capture_output=True, text=True,
        )
        pauses = re.findall(r"silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)", p_sil.stderr)
        print(f"\n=== {sid.upper()} ({dur:.2f}s | {sr}Hz ch={ch} | {sz:,} bytes) | {trim_path.name} ===")
        if not pauses:
            print("  (no pauses >= 0.10s detected)")
        for end_t, sdur in pauses:
            start_t = float(end_t) - float(sdur)
            print(f"  pause: {start_t:.2f}s -> {float(end_t):.2f}s ({float(sdur):.2f}s)")
    print(f"\nTOTAL TRIMMED VO DURATION: {total_dur:.2f}s")


def main() -> None:
    configure_stdio()
    parser = argparse.ArgumentParser(description="Prepare EP 05 batched Fenrir TTS audio and silencedetect pauses.")
    parser.add_argument("--scene", help="Optional single scene ID (e.g., s01) to re-synthesize/trim.")
    parser.add_argument("--tts-only", action="store_true", help="Only synthesize raw WAVs.")
    parser.add_argument("--split-only", action="store_true", help="Re-split existing batch WAVs.")
    parser.add_argument("--trim-only", action="store_true", help="Only trim and analyze existing scene WAVs.")
    parser.add_argument("--tempo", type=float, default=1.05, help="Pitch-preserved FFmpeg atempo multiplier (default: 1.05).")
    args = parser.parse_args()

    if args.split_only:
        data = json.loads(STORYLINE_PATH.read_text(encoding="utf-8"))
        scenes_map = {sc["id"].lower(): sc for sc in data["scenes"]}
        for bname, sids in BATCHES:
            split_batch_wav(RAW_DIR / f"ep05_{bname}.wav", sids, scenes_map)
        trim_and_analyze(args.scene, tempo=args.tempo)
    elif args.tts_only:
        generate_tts(args.scene)
    elif args.trim_only:
        trim_and_analyze(args.scene, tempo=args.tempo)
    else:
        generate_tts(args.scene)
        trim_and_analyze(args.scene, tempo=args.tempo)


if __name__ == "__main__":
    main()
