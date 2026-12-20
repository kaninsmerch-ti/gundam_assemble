"""
Generate EP 03 Thai TTS audio (.mp3 + .vtt) via edge-tts, trim leading/trailing
silence to 48kHz stereo .wav, and print silencedetect + VTT cue timestamps.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import subprocess
from pathlib import Path

import imageio_ffmpeg

ROOT_DIR = Path(__file__).resolve().parent.parent
STORYLINE_PATH = ROOT_DIR / "canva" / "Gundam Assemble" / "EP03" / "ep03-storyline.json"
AUDIO_DIR = ROOT_DIR / "assets" / "audio" / "ep03_scenes"
TRIM_DIR = AUDIO_DIR / "trimmed"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


async def generate_tts(target_scene: str | None = None) -> None:
    import edge_tts

    data = json.loads(STORYLINE_PATH.read_text(encoding="utf-8"))
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    for sc in data["scenes"]:
        sid = sc["id"].lower()
        if target_scene and sid != target_scene.lower():
            continue
        text = sc["vo_phonetic"]
        mp3_path = AUDIO_DIR / f"ep03_{sid}.mp3"
        vtt_path = AUDIO_DIR / f"ep03_{sid}.vtt"
        comm = edge_tts.Communicate(text, voice="th-TH-NiwatNeural", rate="+8%", pitch="+0Hz")
        submaker = edge_tts.SubMaker()
        with open(mp3_path, "wb") as f:
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    f.write(chunk["data"])
                elif chunk["type"] in ("WordBoundary", "SentenceBoundary"):
                    submaker.feed(chunk)
        vtt_path.write_text(submaker.get_srt(), encoding="utf-8")
        print(f"TTS OK: {mp3_path.name} ({mp3_path.stat().st_size:,} bytes)")


def trim_and_analyze(target_scene: str | None = None) -> None:
    TRIM_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(STORYLINE_PATH.read_text(encoding="utf-8"))
    for sc in data["scenes"]:
        sid = sc["id"].lower()
        if target_scene and sid != target_scene.lower():
            continue
        mp3_path = AUDIO_DIR / f"ep03_{sid}.mp3"
        wav_path = TRIM_DIR / f"ep03_{sid}_trim.wav"
        subprocess.run(
            [
                FFMPEG, "-y", "-i", str(mp3_path),
                "-af", "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.18:stop_threshold=-45dB",
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
                str(wav_path),
            ],
            capture_output=True, text=True, check=True,
        )
        p_dur = subprocess.run([FFMPEG, "-i", str(wav_path)], capture_output=True, text=True)
        m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", p_dur.stderr)
        dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else 0.0

        p_sil = subprocess.run(
            [FFMPEG, "-i", str(wav_path), "-af", "silencedetect=noise=-32dB:d=0.10", "-f", "null", "-"],
            capture_output=True, text=True,
        )
        pauses = re.findall(r"silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)", p_sil.stderr)
        print(f"\n=== {sid.upper()} ({dur:.2f}s) | {wav_path.name} ===")
        for end_t, sdur in pauses:
            start_t = float(end_t) - float(sdur)
            print(f"  pause: {start_t:.2f}s -> {float(end_t):.2f}s ({float(sdur):.2f}s)")
        vtt_path = AUDIO_DIR / f"ep03_{sid}.vtt"
        if vtt_path.exists():
            print("  SRT/VTT:")
            for line in vtt_path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    print(f"    {line}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scene", help="Optional single scene ID (e.g., s01) to synthesize/trim.")
    parser.add_argument("--tts-only", action="store_true")
    parser.add_argument("--trim-only", action="store_true")
    args = parser.parse_args()
    if args.tts_only:
        asyncio.run(generate_tts(args.scene))
    elif args.trim_only:
        trim_and_analyze(args.scene)
    else:
        asyncio.run(generate_tts(args.scene))
        trim_and_analyze(args.scene)


if __name__ == "__main__":
    main()
