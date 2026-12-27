"""Reusable Gundam Assemble episode Thai TTS generator.

Primary engine: PaxaLabs TTS (`paxa-tts-flash-v2`, default voice: `kluaytod`)
Secondary fallback: Gemini TTS (`gemini-3.8-flash-tts`, voice: `Fenrir`)
Zero-cost fallback: local `edge-tts` (`th-TH-NiwatNeural`, reads `vo_phonetic`)

Reads any `<ep>-storyline.json`, synthesizes raw scene audio, trims silence,
applies optional pitch-preserved `atempo`, normalizes to -15 LUFS stereo
48 kHz WAV, prints `silencedetect` pauses, and saves `vo_timings.json`.
"""

from __future__ import annotations

import argparse
import asyncio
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
ENV_PATHS = (
    ROOT_DIR / ".env",
    Path(r"C:\Time\Project\Affiliate Deals\video-production\.env"),
    Path(r"C:\Time\Project\Affiliate Deals\.env"),
)

PAXA_API_BASE = "https://api.paxalabs.com/v1"
PAXA_TTS_URL = f"{PAXA_API_BASE}/tts"
DEFAULT_PAXA_MODEL = "paxa-tts-flash-v2"
DEFAULT_PAXA_VOICE = "kluaytod"
DEFAULT_PAXA_SPEED = 1.0
DEFAULT_PAXA_LANGUAGE = "th"
DEFAULT_GEMINI_MODEL = "gemini-3.8-flash-tts"
DEFAULT_GEMINI_VOICE = "Fenrir"
DEFAULT_EDGE_VOICE = "th-TH-NiwatNeural"
DEFAULT_STYLE = (
    "High-energy Thai gamer and Gunpla builder sharing an exciting discovery with a friend. "
    "Punchy, lively, natural Thai cadence."
)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


def configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def load_env_key(var_names: tuple[str, ...]) -> str | None:
    for var in var_names:
        val = os.environ.get(var, "").strip()
        if val:
            return val
    for env_path in ENV_PATHS:
        if not env_path.exists():
            continue
        for raw_line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            if key.strip() in var_names:
                cleaned = value.strip().strip('"').strip("'")
                if cleaned:
                    return cleaned
    return None


def load_paxa_api_key() -> str | None:
    return load_env_key(("PAXA_API_KEY",))


def load_gemini_api_key() -> str | None:
    return load_env_key(("GEMINI_API_KEY", "GOOGLE_API_KEY"))


def clean_vo_for_tts(text: str) -> str:
    return (
        text.replace(" → ", ", ")
        .replace(" +2", " บวก 2")
        .replace(" +1", " บวก 1")
        .replace(" +3", " บวก 3")
        .replace(" — ", ", ")
    )


def convert_tags_for_paxa(text: str, style: str | None = None, use_style_tags: bool = True) -> str:
    """Translate Gemini <...> tags to PaxaLabs [...] tags and prepend optional [style]."""
    out = clean_vo_for_tts(text).strip()
    replacements = [
        (r"<\s*short\s+pause\s*>", "[short pause]"),
        (r"<\s*long\s+pause\s*>", "[long pause]"),
        (r"<\s*pause\s*>", "[pause]"),
        (r"<\s*laughs?\s*>", "[laughs]"),
        (r"<\s*sighs?\s*>", "[sighs]"),
        (r"<\s*breath\s*>", ""),
        (r"<\s*cough\s*>", ""),
    ]
    for pattern, repl in replacements:
        out = re.sub(pattern, repl, out, flags=re.IGNORECASE)
    out = re.sub(r"<(?!/?(?:emph|whisper)\b)[^>]+>", "", out, flags=re.IGNORECASE)
    out = re.sub(r"\s{2,}", " ", out).strip()
    if use_style_tags and style:
        clean_style = style.replace("[", "").replace("]", "").strip()
        if clean_style:
            out = f"[{clean_style}] {out}"
    return out


def strip_paxa_brackets(text: str) -> str:
    out = re.sub(r"\[[^\]]*\]", " ", text)
    return re.sub(r"\s{2,}", " ", out).strip()


def build_paxa_scene_text(sc: dict, use_style_tags: bool = True) -> str:
    vo_segs = sc.get("vo_segments")
    if vo_segs:
        parts = [
            convert_tags_for_paxa(
                str(seg.get("text", "")),
                style=str(seg.get("style", "") or "").strip() or None,
                use_style_tags=use_style_tags,
            )
            for seg in vo_segs
            if str(seg.get("text", "")).strip()
        ]
        return " ".join(p for p in parts if p)
    style = str(sc.get("vo_style", "") or DEFAULT_STYLE).strip() or None
    return convert_tags_for_paxa(str(sc.get("vo_thai", "")), style=style, use_style_tags=use_style_tags)


def inspect_wav(wav_path: Path) -> tuple[int, int, float, int]:
    size_bytes = wav_path.stat().st_size
    with wave.open(str(wav_path), "rb") as wf:
        sample_rate = wf.getframerate()
        channels = wf.getnchannels()
        frames = wf.getnframes()
        duration = frames / float(sample_rate) if sample_rate else 0.0
    return sample_rate, channels, duration, size_bytes


def list_paxa_voices(gender: str | None = None) -> None:
    import requests

    api_key = load_paxa_api_key()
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
        raise RuntimeError(f"Failed to list PaxaLabs voices: {last_err}")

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


def synthesize_paxa_wav(
    api_key: str,
    text: str,
    voice: str,
    model: str,
    speed: float,
    language: str,
    out_path: Path,
) -> str | None:
    import requests

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    cur_text = text
    stripped_once = False
    retries_left = 2

    while True:
        payload = {
            "text": cur_text,
            "voice": voice,
            "model": model,
            "format": "wav",
            "sample_rate": 24000,
            "speed": round(max(0.5, min(1.5, speed)), 3),
            "language": language,
            "stream": False,
        }
        resp = requests.post(PAXA_TTS_URL, json=payload, headers=headers, timeout=60)
        if resp.status_code == 200:
            if not resp.content or len(resp.content) < 512:
                raise RuntimeError(f"PaxaLabs returned empty/tiny audio ({len(resp.content)} bytes)")
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_bytes(resp.content)
            return resp.headers.get("x-credits-charged")

        title = ""
        detail = ""
        try:
            body = resp.json()
            title = str(body.get("title", "") or "")
            detail = str(body.get("detail", "") or "")
        except Exception:
            detail = resp.text[:300]

        err_msg = f"HTTP {resp.status_code} {title}: {detail}".strip()
        if resp.status_code == 401 or title == "unauthorized":
            raise RuntimeError(f"PaxaLabs auth failed ({err_msg}). Check PAXA_API_KEY (starts with 'pxa_').")
        if resp.status_code == 402 or title == "insufficient_credits":
            raise RuntimeError(f"PaxaLabs insufficient credits ({err_msg}).")
        if resp.status_code == 400 and title == "tag_invalid" and not stripped_once:
            stripped_once = True
            cur_text = strip_paxa_brackets(cur_text)
            print("  tag_invalid -> retrying without [...] tags...", flush=True)
            continue
        if resp.status_code == 429 and retries_left > 0:
            retries_left -= 1
            retry_after_raw = resp.headers.get("Retry-After", "").strip()
            try:
                wait_s = min(30, max(1, int(float(retry_after_raw)))) if retry_after_raw else 5
            except ValueError:
                wait_s = 5
            print(f"  rate/concurrency limit ({title or 429}) -> waiting {wait_s}s...", flush=True)
            time.sleep(wait_s)
            continue
        raise RuntimeError(f"PaxaLabs TTS failed: {err_msg}")


def synthesize_gemini_scene(client, segments: list[tuple[str, str]], voice: str, out_path: Path) -> None:
    content_items = [
        {
            "type": "text",
            "text": text,
            "annotations": [{"type": "speech_metadata", "style": style}],
        }
        for text, style in segments
    ]
    for attempt in range(1, 3):
        try:
            interaction = client.interactions.create(
                model=DEFAULT_GEMINI_MODEL,
                input=[{"type": "user_input", "content": content_items}],
                response_format={"type": "audio"},
                generation_config={"speech_config": [{"voice": voice}]},
            )
            output_audio = getattr(interaction, "output_audio", None)
            data = getattr(output_audio, "data", None) if output_audio else None
            if not data:
                raise RuntimeError(f"Empty audio payload for {out_path.name}")
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_bytes(base64.b64decode(data))
            return
        except Exception as exc:
            print(f"  Gemini attempt {attempt}/2 failed for {out_path.name}: {exc}", flush=True)
            if attempt == 2 or "per day" in str(exc).lower():
                raise
            time.sleep(2)


async def synth_edge_tts(text: str, out_mp3: Path, voice: str) -> None:
    import edge_tts

    clean = re.sub(r"<[^>]+>", " ", text)
    clean = re.sub(r"\[[^\]]*\]", " ", clean)
    clean = re.sub(r"\s{2,}", " ", clean).strip()
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(1, 4):
        try:
            comm = edge_tts.Communicate(text=clean, voice=voice, rate="+8%")
            await comm.save(str(out_mp3))
            return
        except Exception as exc:
            print(f"  edge-tts attempt {attempt}/3 failed: {exc}", flush=True)
            if attempt == 3:
                raise
            await asyncio.sleep(1.5 * attempt)


def derive_prefix(storyline: dict, storyline_path: Path) -> str:
    ep_code = str(storyline.get("episode_code", "") or "").strip()
    if ep_code:
        slug = re.sub(r"[^a-z0-9]+", "", ep_code.lower())
        if slug:
            return slug
    m = re.match(r"([a-z0-9]+)", storyline_path.stem.lower())
    return m.group(1) if m else "ep"


def generate_tts(
    storyline: dict,
    raw_dir: Path,
    prefix: str,
    engine_mode: str,
    voice_override: str | None,
    model: str,
    speed: float,
    language: str,
    use_style_tags: bool,
    force_regen: bool,
    no_edge_fallback: bool,
    target_scene: str | None = None,
) -> tuple[dict[str, Path], str]:
    scenes = [
        sc for sc in storyline.get("scenes", [])
        if not target_scene or str(sc["id"]).lower() == target_scene.lower()
    ]
    raw_dir.mkdir(parents=True, exist_ok=True)

    # 1. PaxaLabs primary
    if engine_mode in ("auto", "paxa"):
        paxa_key = load_paxa_api_key()
        if paxa_key:
            paxa_voice = voice_override or DEFAULT_PAXA_VOICE
            try:
                out_map: dict[str, Path] = {}
                print(
                    f"[tts] Using PaxaLabs {model} (voice={paxa_voice}, speed={speed}, lang={language})",
                    flush=True,
                )
                for idx, sc in enumerate(scenes):
                    sid = str(sc["id"]).lower()
                    raw_path = raw_dir / f"{prefix}_{sid}.wav"
                    if not force_regen and raw_path.exists() and raw_path.stat().st_size > 10000:
                        sr, ch, dur, sz = inspect_wav(raw_path)
                        print(f"CACHE OK {raw_path.name} | {sr}Hz ch={ch} | {dur:.2f}s | {sz:,} bytes")
                        out_map[sid] = raw_path
                        continue
                    text = build_paxa_scene_text(sc, use_style_tags=use_style_tags)
                    credits = synthesize_paxa_wav(
                        api_key=paxa_key,
                        text=text,
                        voice=paxa_voice,
                        model=model,
                        speed=speed,
                        language=language,
                        out_path=raw_path,
                    )
                    sr, ch, dur, sz = inspect_wav(raw_path)
                    cr_info = f" | credits={credits}" if credits is not None else ""
                    print(f"RAW OK  {raw_path.name} | {sr}Hz ch={ch} | {dur:.2f}s | {sz:,} bytes{cr_info}")
                    out_map[sid] = raw_path
                    if idx < len(scenes) - 1:
                        time.sleep(0.3)
                return out_map, f"paxa:{model}:{paxa_voice}"
            except Exception as exc:
                print(f"[tts] PaxaLabs failed ({exc}); falling back.", flush=True)
        else:
            print("[tts] No PAXA_API_KEY found; falling back.", flush=True)

    # 2. Gemini secondary fallback
    if engine_mode in ("auto", "gemini"):
        gem_key = load_gemini_api_key()
        if gem_key:
            gem_voice = voice_override if engine_mode == "gemini" and voice_override else DEFAULT_GEMINI_VOICE
            try:
                from google import genai

                client = genai.Client(
                    api_key=gem_key,
                    http_options={"api_version": "v1beta", "timeout": 45000, "retry_options": {"attempts": 1}},
                )
                out_map = {}
                print(f"[tts] Using Gemini {DEFAULT_GEMINI_MODEL} (voice={gem_voice})", flush=True)
                for sc in scenes:
                    sid = str(sc["id"]).lower()
                    raw_path = raw_dir / f"{prefix}_{sid}.wav"
                    if not force_regen and raw_path.exists() and raw_path.stat().st_size > 10000:
                        out_map[sid] = raw_path
                        continue
                    vo_segs = sc.get("vo_segments")
                    if vo_segs:
                        segments = [
                            (clean_vo_for_tts(str(seg["text"])), str(seg.get("style", DEFAULT_STYLE)))
                            for seg in vo_segs
                        ]
                    else:
                        segments = [(clean_vo_for_tts(str(sc.get("vo_thai", ""))), str(sc.get("vo_style", DEFAULT_STYLE)))]
                    synthesize_gemini_scene(client, segments, gem_voice, raw_path)
                    sr, ch, dur, sz = inspect_wav(raw_path)
                    print(f"RAW OK  {raw_path.name} | {sr}Hz ch={ch} | {dur:.2f}s | {sz:,} bytes")
                    out_map[sid] = raw_path
                return out_map, f"gemini:{DEFAULT_GEMINI_MODEL}:{gem_voice}"
            except Exception as exc:
                print(f"[tts] Gemini failed ({exc}); falling back.", flush=True)
        else:
            print("[tts] No GEMINI_API_KEY found; falling back.", flush=True)

    # 3. edge-tts $0 fallback
    if no_edge_fallback and engine_mode != "edge":
        raise RuntimeError("All cloud TTS engines failed and --no-edge-fallback was set.")

    edge_voice = voice_override if engine_mode == "edge" and voice_override else DEFAULT_EDGE_VOICE
    print(f"[tts] Using edge-tts fallback (voice={edge_voice})", flush=True)
    out_map = {}
    for sc in scenes:
        sid = str(sc["id"]).lower()
        raw_path = raw_dir / f"{prefix}_{sid}.mp3"
        spoken = str(sc.get("vo_phonetic") or sc.get("vo_thai") or "").strip()
        asyncio.run(synth_edge_tts(spoken, raw_path, edge_voice))
        print(f"RAW OK  {raw_path.name} | {raw_path.stat().st_size:,} bytes")
        out_map[sid] = raw_path
    return out_map, f"edge-tts:{edge_voice}"


def trim_and_analyze(
    storyline: dict,
    audio_dir: Path,
    raw_dir: Path,
    trim_dir: Path,
    prefix: str,
    engine_used: str,
    tempo: float = 1.00,
    target_lufs: float = -15.0,
    target_scene: str | None = None,
) -> None:
    trim_dir.mkdir(parents=True, exist_ok=True)
    total_dur = 0.0
    af_filter = (
        "silenceremove=start_periods=1:start_threshold=-45dB:"
        "stop_periods=-1:stop_duration=0.45:stop_threshold=-45dB"
    )
    if abs(tempo - 1.0) > 0.001:
        af_filter += f",atempo={tempo:.3f}"
    af_filter += f",loudnorm=I={target_lufs}:TP=-1.0:LRA=7"

    timings: dict[str, dict] = {}
    timings_path = audio_dir / "vo_timings.json"
    if timings_path.exists():
        try:
            timings = json.loads(timings_path.read_text(encoding="utf-8"))
        except Exception:
            timings = {}

    for sc in storyline.get("scenes", []):
        sid = str(sc["id"]).lower()
        if target_scene and sid != target_scene.lower():
            continue
        raw_wav = raw_dir / f"{prefix}_{sid}.wav"
        raw_mp3 = raw_dir / f"{prefix}_{sid}.mp3"
        raw_path = raw_wav if raw_wav.exists() else raw_mp3
        if not raw_path.exists():
            raise FileNotFoundError(f"Missing raw audio for {sid.upper()}: tried {raw_wav.name} and {raw_mp3.name}")

        trim_path = trim_dir / f"{prefix}_{sid}_trim.wav"
        subprocess.run(
            [
                FFMPEG, "-y", "-i", str(raw_path),
                "-af", af_filter,
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
                str(trim_path),
            ],
            capture_output=True, text=True, encoding="utf-8", errors="replace", check=True,
        )

        sr, ch, dur, sz = inspect_wav(trim_path)
        total_dur += dur

        p_sil = subprocess.run(
            [FFMPEG, "-i", str(trim_path), "-af", "silencedetect=noise=-32dB:d=0.10", "-f", "null", "-"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        pauses = re.findall(r"silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)", p_sil.stderr)
        print(f"\n=== {sid.upper()} ({dur:.2f}s | {sr}Hz ch={ch} | {sz:,} bytes | {engine_used}) | {trim_path.name} ===")
        pause_list = []
        if not pauses:
            print("  (no pauses >= 0.10s detected)")
        for end_t, sdur in pauses:
            start_t = float(end_t) - float(sdur)
            print(f"  pause: {start_t:.2f}s -> {float(end_t):.2f}s ({float(sdur):.2f}s)")
            pause_list.append({"start": round(start_t, 3), "end": round(float(end_t), 3), "dur": round(float(sdur), 3)})

        timings[sid.upper()] = {
            "wav": str(trim_path),
            "duration": round(dur, 3),
            "engine": engine_used,
            "pauses": pause_list,
        }

    timings_path.write_text(json.dumps(timings, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nTOTAL TRIMMED VO DURATION: {total_dur:.2f}s")
    print(f"Saved timings -> {timings_path}")


def main() -> int:
    configure_stdio()
    parser = argparse.ArgumentParser(description="Prepare Gundam Assemble episode Thai TTS (PaxaLabs primary).")
    parser.add_argument("--storyline", type=Path, help="Path to <ep>-storyline.json.")
    parser.add_argument("--out-dir", type=Path, help="Optional output audio directory.")
    parser.add_argument("--prefix", help="Filename prefix (default: derived from episode_code, e.g. ep07).")
    parser.add_argument("--engine", choices=("auto", "paxa", "gemini", "edge"), default="auto")
    parser.add_argument("--voice", help="Override voice ID (default: kluaytod / Fenrir / th-TH-NiwatNeural).")
    parser.add_argument("--model", default=DEFAULT_PAXA_MODEL, help=f"PaxaLabs model ID (default: {DEFAULT_PAXA_MODEL}).")
    parser.add_argument("--speed", type=float, default=DEFAULT_PAXA_SPEED, help="PaxaLabs speed (0.5..1.5).")
    parser.add_argument("--language", choices=("auto", "th", "en", "zh"), default=DEFAULT_PAXA_LANGUAGE)
    parser.add_argument("--tempo", type=float, default=1.00, help="FFmpeg atempo multiplier (default: 1.00).")
    parser.add_argument("--scene", help="Optional single scene ID (e.g., s01).")
    parser.add_argument("--tts-only", action="store_true", help="Only synthesize raw audio.")
    parser.add_argument("--trim-only", action="store_true", help="Only trim and analyze existing raw audio.")
    parser.add_argument("--no-style-tags", action="store_true", help="Do not prepend [style] tags for PaxaLabs.")
    parser.add_argument("--force-regen", action="store_true", help="Regenerate cached raw audio files.")
    parser.add_argument("--no-edge-fallback", action="store_true", help="Fail if cloud TTS engines fail.")
    parser.add_argument("--list-voices", action="store_true", help="List available PaxaLabs voices and exit.")
    parser.add_argument("--gender", choices=("m", "f"), help="Optional gender filter for --list-voices.")
    parser.add_argument("--check", action="store_true", help="Check requests/API key availability and exit.")
    args = parser.parse_args()

    if args.check:
        try:
            import requests

            req_status = f"ok ({requests.__version__})"
        except ImportError:
            req_status = "MISSING"
        print(f"requests: {req_status}")
        print(f"PAXA_API_KEY: {'found' if load_paxa_api_key() else 'missing'}")
        print(f"GEMINI_API_KEY: {'found' if load_gemini_api_key() else 'missing'}")
        print(f"default_paxa: {DEFAULT_PAXA_MODEL} / {DEFAULT_PAXA_VOICE}")
        return 0

    if args.list_voices:
        list_paxa_voices(args.gender)
        return 0

    if not args.storyline:
        parser.error("--storyline is required unless --check or --list-voices is used.")

    storyline_path = args.storyline.resolve()
    storyline = json.loads(storyline_path.read_text(encoding="utf-8"))
    prefix = args.prefix or derive_prefix(storyline, storyline_path)

    if args.out_dir:
        audio_dir = args.out_dir.resolve()
    else:
        eng_tag = "paxa" if args.engine == "auto" else args.engine
        audio_dir = ROOT_DIR / "assets" / "audio" / f"{prefix}_{eng_tag}_scenes"
    raw_dir = audio_dir / "raw"
    trim_dir = audio_dir / "trimmed"

    engine_used = "cached"
    if not args.trim_only:
        _, engine_used = generate_tts(
            storyline=storyline,
            raw_dir=raw_dir,
            prefix=prefix,
            engine_mode=args.engine,
            voice_override=args.voice,
            model=args.model,
            speed=args.speed,
            language=args.language,
            use_style_tags=not args.no_style_tags,
            force_regen=args.force_regen,
            no_edge_fallback=args.no_edge_fallback,
            target_scene=args.scene,
        )
    if not args.tts_only:
        trim_and_analyze(
            storyline=storyline,
            audio_dir=audio_dir,
            raw_dir=raw_dir,
            trim_dir=trim_dir,
            prefix=prefix,
            engine_used=engine_used,
            tempo=args.tempo,
            target_scene=args.scene,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
