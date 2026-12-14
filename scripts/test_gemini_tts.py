"""Generate Thai Gemini 3.8 Flash TTS audition WAVs to compare against edge-tts."""

from __future__ import annotations

import argparse
import base64
import importlib.metadata
import os
import subprocess
import sys
import wave
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT_DIR / ".env"
OUT_DIR = ROOT_DIR / "assets" / "audio" / "gemini_tts_tests"
MODEL_ID = "gemini-3.8-flash-tts"

MIXED_TEXT = (
    "สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย "
    "จนผมไปลองจัดกล่องนี้มาครับ Gundam Assemble บอร์ดเกมกันพลาตัวจิ๋วจาก Bandai "
    "ที่เอาหุ่นมาลงกระดานสู้กันได้จริง"
)

PHONETIC_TEXT = (
    "สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย "
    "จนผมไปลองจัดกล่องนี้มาครับ กันดั้ม แอสเซมเบิล บอร์ดเกมกันพลาตัวจิ๋วจากบันได "
    "ที่เอาหุ่นมาลงกระดานสู้กันได้จริง"
)

DEFAULT_TESTS: list[tuple[str, str, str, str]] = [
    (
        "01-puck-upbeat-mixed.wav",
        "Puck",
        MIXED_TEXT,
        "Casual, energetic Thai male hobbyist talking to a friend on TikTok/Reels. "
        "Fast-paced, upbeat, natural conversational Thai rhythm, warm and authentic.",
    ),
    (
        "02-fenrir-excitable-mixed.wav",
        "Fenrir",
        MIXED_TEXT,
        "High-energy Thai gamer and Gunpla builder sharing an exciting discovery with a friend. "
        "Punchy, lively, natural Thai cadence.",
    ),
    (
        "03-charon-informative-mixed.wav",
        "Charon",
        MIXED_TEXT,
        "Confident, friendly Thai tabletop game reviewer explaining a cool new hobby kit to a peer. "
        "Clear, engaging, modern Thai tone.",
    ),
    (
        "04-puck-upbeat-phonetic.wav",
        "Puck",
        PHONETIC_TEXT,
        "Casual, energetic Thai male hobbyist talking to a friend on TikTok/Reels. "
        "Fast-paced, upbeat, natural conversational Thai rhythm, warm and authentic.",
    ),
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


def inspect_wav(wav_path: Path) -> tuple[int, int, float, int]:
    size_bytes = wav_path.stat().st_size
    with wave.open(str(wav_path), "rb") as wf:
        sample_rate = wf.getframerate()
        channels = wf.getnchannels()
        frames = wf.getnframes()
        duration = frames / float(sample_rate) if sample_rate else 0.0
    return sample_rate, channels, duration, size_bytes


def convert_to_mp3(wav_path: Path) -> Path | None:
    try:
        import imageio_ffmpeg
        ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    except Exception as exc:
        print(f"WARN MP3 conversion skipped ({exc})")
        return None

    mp3_path = wav_path.with_suffix(".mp3")
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(wav_path),
            "-ar",
            "48000",
            "-ac",
            "2",
            "-b:a",
            "192k",
            "-map_metadata",
            "-1",
            str(mp3_path),
        ],
        check=True,
        capture_output=True,
    )
    return mp3_path


def synthesize_wav(client, text: str, voice: str, style: str, out_path: Path) -> None:
    content_item: dict[str, object] = {"type": "text", "text": text}
    if style:
        content_item["annotations"] = [{"type": "speech_metadata", "style": style}]

    interaction = client.interactions.create(
        model=MODEL_ID,
        input=[{"type": "user_input", "content": [content_item]}],
        response_format={"type": "audio"},
        generation_config={"speech_config": [{"voice": voice}]},
    )

    output_audio = getattr(interaction, "output_audio", None)
    data = getattr(output_audio, "data", None) if output_audio else None
    if not data:
        raise RuntimeError(f"No audio returned for voice '{voice}' ({out_path.name}).")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(base64.b64decode(data))
    sample_rate, channels, duration, size_bytes = inspect_wav(out_path)
    mp3_path = convert_to_mp3(out_path)
    mp3_info = f" | {mp3_path.name} ({mp3_path.stat().st_size:,} bytes)" if mp3_path else ""
    print(
        f"OK   {out_path.name} | voice={voice} | {sample_rate}Hz ch={channels} "
        f"| {duration:.2f}s | {size_bytes:,} bytes{mp3_info}"
    )


def run_voice_design(client) -> None:
    try:
        created_voice = client.voices.create(
            store=True,
            voice={
                "model": MODEL_ID,
                "type": "prompted",
                "display_name": "Thai Gunpla Peer",
                "gender": "male",
                "language_code": "th-TH",
                "prompted": {
                    "input": (
                        "A friendly young Thai male tabletop gamer in his late 20s, "
                        "natural Bangkok Thai accent, energetic and relatable like talking to a hobby friend."
                    )
                },
            },
        )
        print(f"Designed voice ID: {created_voice.id}")
        out_path = OUT_DIR / "05-designed-thai-gamer.wav"
        synthesize_wav(
            client,
            MIXED_TEXT,
            created_voice.id,
            "Natural, upbeat conversational Thai hobbyist tone.",
            out_path,
        )
    except Exception as exc:
        print(f"WARN Voice Design step skipped/failed: {exc}")


def main() -> int:
    configure_stdio()

    parser = argparse.ArgumentParser(description="Test Gemini 3.8 Flash TTS for Thai Reel narration.")
    parser.add_argument("--check", action="store_true", help="Verify SDK install and GEMINI_API_KEY availability.")
    parser.add_argument("--voice-design", action="store_true", help="Also create and audition a custom Voice Design persona.")
    parser.add_argument("--text", help="Custom transcript text for a single-shot generation.")
    parser.add_argument("--voice", default="Puck", help="Voice name or voice_... ID for --text mode (default: Puck).")
    parser.add_argument(
        "--style",
        default="Casual, energetic Thai male hobbyist talking to a friend on TikTok/Reels.",
        help="speech_metadata style instruction for --text mode.",
    )
    parser.add_argument("--out", help="Output WAV path for --text mode.")
    args = parser.parse_args()

    try:
        from google import genai
    except ImportError as exc:
        print(f"ERROR google-genai import failed: {exc}")
        return 1

    try:
        sdk_version = importlib.metadata.version("google-genai")
    except importlib.metadata.PackageNotFoundError:
        sdk_version = "unknown"

    api_key = load_api_key()

    if args.check:
        dummy_client_ok = hasattr(genai, "Client")
        print(f"google-genai: {sdk_version} (Client={dummy_client_ok})")
        print(f"GEMINI_API_KEY: {'found' if api_key else 'missing'}")
        return 0

    if not api_key:
        print(
            "ERROR GEMINI_API_KEY is not set. Add GEMINI_API_KEY=your_key_here to "
            f"{ENV_PATH} or set it in the environment."
        )
        return 1

    client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})
    if not hasattr(client, "interactions"):
        print("ERROR client.interactions is unavailable in this google-genai version.")
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    if args.text:
        out_path = Path(args.out) if args.out else (OUT_DIR / f"custom-{args.voice.lower()}.wav")
        synthesize_wav(client, args.text, args.voice, args.style, out_path)
        return 0

    for fname, voice, text, style in DEFAULT_TESTS:
        synthesize_wav(client, text, voice, style, OUT_DIR / fname)

    if args.voice_design:
        run_voice_design(client)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
