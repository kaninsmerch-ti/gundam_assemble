"""
Generate EP 04 Thai TTS audio via Gemini 3.8 Flash TTS (Fenrir),
trim leading/trailing silence to 48kHz stereo .wav, and print silencedetect pauses.
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import wave
from pathlib import Path

import imageio_ffmpeg

ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT_DIR / ".env"
STORYLINE_PATH = ROOT_DIR / "canva" / "Gundam Assemble" / "EP04" / "ep04-storyline.json"
AUDIO_DIR = ROOT_DIR / "assets" / "audio" / "ep04_fenrir_scenes"
RAW_DIR = AUDIO_DIR / "raw"
TRIM_DIR = AUDIO_DIR / "trimmed"

MODEL_ID = "gemini-3.8-flash-tts"
VOICE = "Fenrir"
STYLE = (
    "High-energy Thai gamer and Gunpla builder sharing an exciting discovery with a friend. "
    "Punchy, lively, natural Thai cadence."
)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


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


def stitch_wavs(wav_bytes_list: list[bytes], out_path: Path, pause_s: float = 0.35) -> None:
    params = None
    frames_out: list[bytes] = []
    for idx, wb in enumerate(wav_bytes_list):
        with wave.open(io.BytesIO(wb), "rb") as wf:
            p = wf.getparams()
            if params is None:
                params = p
            frames_out.append(wf.readframes(wf.getnframes()))
        if idx < len(wav_bytes_list) - 1 and pause_s > 0:
            n_silence = int(params.framerate * pause_s)
            frames_out.append(b"\x00" * (n_silence * params.nchannels * params.sampwidth))
    assert params is not None
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_path), "wb") as wf:
        wf.setparams(params)
        for chunk in frames_out:
            wf.writeframes(chunk)


def synthesize_scene(client, segments: list[tuple[str, str]], out_path: Path, per_segment: bool = False) -> None:
    if per_segment and len(segments) > 1:
        parts: list[bytes] = []
        for idx, (text, style) in enumerate(segments, start=1):
            print(f"  [seg {idx}/{len(segments)}] {text}")
            content_items: list[dict[str, object]] = [
                {
                    "type": "text",
                    "text": text,
                    "annotations": [{"type": "speech_metadata", "style": style}],
                }
            ]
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
                        raise RuntimeError(f"Empty audio payload for {out_path.name} seg {idx}")
                    parts.append(base64.b64decode(data))
                    break
                except Exception as exc:
                    print(f"  Attempt {attempt}/3 failed for seg {idx}: {exc}")
                    if attempt == 3:
                        raise
                    time.sleep(2)
        stitch_wavs(parts, out_path, pause_s=0.35)
        sr, ch, dur, sz = inspect_wav(out_path)
        print(f"RAW OK  {out_path.name} (stitched {len(parts)} segs) | {sr}Hz ch={ch} | {dur:.2f}s | {sz:,} bytes")
        return

    content_items = [
        {
            "type": "text",
            "text": text,
            "annotations": [{"type": "speech_metadata", "style": style}],
        }
        for text, style in segments
    ]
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
            time.sleep(2)


def generate_tts(target_scene: str | None = None, per_segment: bool = False) -> None:
    from google import genai

    api_key = load_api_key()
    if not api_key:
        raise RuntimeError(f"GEMINI_API_KEY not found in environment or {ENV_PATH}")

    client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta", "timeout": 45000})
    data = json.loads(STORYLINE_PATH.read_text(encoding="utf-8"))
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    for sc in data["scenes"]:
        sid = sc["id"].lower()
        if target_scene and sid != target_scene.lower():
            continue
        vo_segs = sc.get("vo_segments")
        if vo_segs:
            segments = [
                (clean_vo_for_tts(str(seg["text"])), str(seg.get("style", STYLE)))
                for seg in vo_segs
            ]
        else:
            segments = [(clean_vo_for_tts(str(sc["vo_thai"])), str(sc.get("vo_style", STYLE)))]
        raw_path = RAW_DIR / f"ep04_{sid}.wav"
        print(f"Synthesizing {sid.upper()} ({VOICE}, {len(segments)} segs, per_seg={per_segment}): {' | '.join(t for t, _ in segments)}")
        synthesize_scene(client, segments, raw_path, per_segment=per_segment)


def trim_and_analyze(target_scene: str | None = None, tempo: float = 1.00) -> None:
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
        raw_path = RAW_DIR / f"ep04_{sid}.wav"
        trim_path = TRIM_DIR / f"ep04_{sid}_trim.wav"
        if not raw_path.exists():
            raise FileNotFoundError(f"Missing raw WAV: {raw_path}")

        subprocess.run(
            [
                FFMPEG,
                "-y",
                "-i",
                str(raw_path),
                "-af",
                af_filter,
                "-ar",
                "48000",
                "-ac",
                "2",
                "-c:a",
                "pcm_s16le",
                str(trim_path),
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        sr, ch, dur, sz = inspect_wav(trim_path)
        total_dur += dur

        p_sil = subprocess.run(
            [FFMPEG, "-i", str(trim_path), "-af", "silencedetect=noise=-32dB:d=0.10", "-f", "null", "-"],
            capture_output=True,
            text=True,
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
    parser = argparse.ArgumentParser(description="Prepare EP 04 Fenrir TTS audio and silencedetect pauses.")
    parser.add_argument("--scene", help="Optional single scene ID (e.g., s01) to synthesize/trim.")
    parser.add_argument("--tts-only", action="store_true", help="Only synthesize raw WAVs.")
    parser.add_argument("--trim-only", action="store_true", help="Only trim and analyze existing raw WAVs.")
    parser.add_argument("--tempo", type=float, default=1.00, help="Pitch-preserved FFmpeg atempo multiplier (default: 1.00).")
    parser.add_argument("--per-segment", action="store_true", help="Synthesize each vo_segments item sequentially and stitch with 0.35s silence.")
    args = parser.parse_args()

    if args.tts_only:
        generate_tts(args.scene, per_segment=args.per_segment)
    elif args.trim_only:
        trim_and_analyze(args.scene, tempo=args.tempo)
    else:
        generate_tts(args.scene, per_segment=args.per_segment)
        trim_and_analyze(args.scene, tempo=args.tempo)


if __name__ == "__main__":
    main()
