"""Audition PaxaLabs (`paxa-tts-flash-v2`) voices on Gundam Assemble Thai+English copy."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
import wave
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_PATHS = (
    ROOT_DIR / ".env",
    Path(r"C:\Time\Project\Affiliate Deals\video-production\.env"),
    Path(r"C:\Time\Project\Affiliate Deals\.env"),
)
OUT_DIR = ROOT_DIR / "assets" / "audio" / "paxa_tts_tests"
PAXA_API_BASE = "https://api.paxalabs.com/v1"
PAXA_TTS_URL = f"{PAXA_API_BASE}/tts"
DEFAULT_MODEL = "paxa-tts-flash-v2"
DEFAULT_VOICES = ["kluaytod", "khaijiao", "massaman", "mooping"]

MIXED_TEXT = (
    "สายต่อกันพลาเคยเป็นปะ ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย "
    "จนผมไปลองจัดกล่องนี้มาครับ Gundam Assemble บอร์ดเกมกันพลาตัวจิ๋วจาก Bandai "
    "ที่เอาหุ่นมาลงกระดานสู้กันได้จริง"
)

DEFAULT_STYLE = (
    "High-energy Thai gamer and Gunpla builder sharing an exciting discovery with a friend, "
    "punchy natural Thai cadence"
)


def configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def load_paxa_api_key() -> str | None:
    env_key = os.environ.get("PAXA_API_KEY", "").strip()
    if env_key:
        return env_key
    for env_path in ENV_PATHS:
        if not env_path.exists():
            continue
        for raw_line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            if key.strip() == "PAXA_API_KEY":
                cleaned = value.strip().strip('"').strip("'")
                if cleaned:
                    return cleaned
    return None


def inspect_wav(wav_path: Path) -> tuple[int, int, float, int]:
    size_bytes = wav_path.stat().st_size
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        frames = wf.getnframes()
        dur = frames / float(sr) if sr else 0.0
    return sr, ch, dur, size_bytes


def convert_to_mp3(wav_path: Path) -> Path | None:
    try:
        import imageio_ffmpeg

        ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    except Exception as exc:
        print(f"WARN MP3 conversion skipped ({exc})")
        return None
    mp3_path = wav_path.with_suffix(".mp3")
    subprocess.run(
        [ffmpeg, "-y", "-i", str(wav_path), "-ar", "48000", "-ac", "2", "-b:a", "192k", "-map_metadata", "-1", str(mp3_path)],
        check=True, capture_output=True,
    )
    return mp3_path


def list_voices(api_key: str | None, gender: str | None) -> None:
    import requests

    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}
    data = None
    last_err = ""
    for url in (f"{PAXA_API_BASE}/voices", f"{PAXA_API_BASE}/audio/voices"):
        try:
            resp = requests.get(url, headers=headers, timeout=20)
            if resp.status_code == 200:
                data = resp.json()
                break
            last_err = f"{url} -> HTTP {resp.status_code}: {resp.text[:200]}"
        except Exception as exc:
            last_err = f"{url} -> {exc}"
    if data is None:
        raise RuntimeError(f"Failed to list voices: {last_err}")

    voices = data.get("voices", data if isinstance(data, list) else [])
    if gender:
        voices = [v for v in voices if str(v.get("gender", "")).lower().startswith(gender.lower())]
    print(f"{'ID':<18} {'G':<3} {'MODEL':<20} {'NAME':<18} DESCRIPTION")
    print("-" * 100)
    for v in voices:
        vid = str(v.get("id", ""))
        g = str(v.get("gender", "") or "-")
        model = str(v.get("model", "") or "-")
        name = str(v.get("name", "") or "-")
        desc = str(v.get("description", "") or "").replace("\n", " ").strip()
        if len(desc) > 60:
            desc = desc[:57] + "..."
        print(f"{vid:<18} {g:<3} {model:<20} {name:<18} {desc}")
    print(f"\nTotal: {len(voices)} voices")


def synthesize_one(
    api_key: str,
    text: str,
    voice: str,
    style: str,
    model: str,
    speed: float,
    language: str,
    use_style_tags: bool,
    out_path: Path,
) -> None:
    import requests

    clean_style = style.replace("[", "").replace("]", "").strip()
    full_text = f"[{clean_style}] {text}" if (use_style_tags and clean_style) else text
    payload = {
        "text": full_text,
        "voice": voice,
        "model": model,
        "format": "wav",
        "sample_rate": 24000,
        "speed": round(max(0.5, min(1.5, speed)), 3),
        "language": language,
        "stream": False,
    }
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    t0 = time.time()
    resp = requests.post(PAXA_TTS_URL, json=payload, headers=headers, timeout=60)
    if resp.status_code != 200:
        raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:300]}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(resp.content)
    sr, ch, dur, sz = inspect_wav(out_path)
    mp3_path = convert_to_mp3(out_path)
    mp3_info = f" | {mp3_path.name} ({mp3_path.stat().st_size:,} bytes)" if mp3_path else ""
    credits = resp.headers.get("x-credits-charged", "?")
    print(
        f"OK   {out_path.name} | voice={voice} | {time.time()-t0:.1f}s | credits={credits} | "
        f"{sr}Hz ch={ch} | {dur:.2f}s | {sz:,} bytes{mp3_info}",
        flush=True,
    )


def main() -> int:
    configure_stdio()
    parser = argparse.ArgumentParser(description="Test PaxaLabs TTS voices for Gundam Assemble Reels.")
    parser.add_argument("--check", action="store_true", help="Verify requests install and PAXA_API_KEY availability.")
    parser.add_argument("--list-voices", action="store_true", help="List available PaxaLabs voices.")
    parser.add_argument("--gender", choices=("m", "f"), help="Optional gender filter for --list-voices.")
    parser.add_argument("--voices", nargs="+", default=DEFAULT_VOICES, help="Voice IDs to audition.")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"PaxaLabs model ID (default: {DEFAULT_MODEL}).")
    parser.add_argument("--text", default=MIXED_TEXT, help="Sample transcript text.")
    parser.add_argument("--style", default=DEFAULT_STYLE, help="Inline [style] direction tag.")
    parser.add_argument("--speed", type=float, default=1.0, help="Speed multiplier (0.5..1.5).")
    parser.add_argument("--language", choices=("auto", "th", "en", "zh"), default="th")
    parser.add_argument("--no-style-tags", action="store_true", help="Do not prepend [style] tag.")
    parser.add_argument("--out", type=Path, help="Output WAV path (when auditing a single voice).")
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR, help="Output directory for batch auditions.")
    args = parser.parse_args()

    try:
        import requests

        req_ok = f"ok ({requests.__version__})"
    except ImportError:
        req_ok = "missing"

    api_key = load_paxa_api_key()
    if args.check:
        print(f"requests: {req_ok}")
        print(f"PAXA_API_KEY: {'found' if api_key else 'missing'}")
        print(f"default_model: {DEFAULT_MODEL}")
        print(f"default_voices: {', '.join(DEFAULT_VOICES)}")
        return 0

    if args.list_voices:
        list_voices(api_key, args.gender)
        return 0

    if not api_key:
        print(
            "ERROR PAXA_API_KEY is not set. Add PAXA_API_KEY=pxa_your_key_here to "
            f"{ROOT_DIR / '.env'} or set it in the environment."
        )
        return 1

    if args.out:
        synthesize_one(
            api_key, args.text, args.voices[0], args.style, args.model, args.speed, args.language,
            not args.no_style_tags, args.out,
        )
        return 0

    out_dir = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    for idx, voice in enumerate(args.voices, start=1):
        out_path = out_dir / f"{idx:02d}-{voice}-mixed.wav"
        try:
            synthesize_one(
                api_key, args.text, voice, args.style, args.model, args.speed, args.language,
                not args.no_style_tags, out_path,
            )
        except Exception as exc:
            print(f"ERR  {voice}: {exc}", flush=True)
        time.sleep(0.3)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
