"""
Gundam Assemble — Reusable Manifest-Driven 9:16 Reel Renderer ($0 Local)
========================================================================
Generates beat-synced Thai TTS audio clips (edge-tts) and renders a broadcast-
polished 1080x1920 H.264 MP4 with:
- Static keyframe Ken Burns (`image` / `png`) or pose-locked Flow clips (`video`)
  with one-way play-once + hold-last-frame retiming (NEVER ping-pong zoom-in/zoom-out)
- Edge-headless Band 1 / Card Spotlight RGBA PNG overlays (`frame0_instant`,
  `slide_up`, `climax_pop`, `beat_cards`, `phrase_subs`)
- Animated Thai Band 3 captions via FFmpeg `libass` (`HarfBuzz`, `Prompt SemiBold`
  `62 px` `SubLine`, `58 px` `SubBox` pill, and `76 px` `Kanit ExtraBold` `SubClimax`):
  `soft_typewriter` (`chunk_fade_ms` default `120 ms` 2-layer smooth per-chunk fade-in),
  `karaoke_highlight`, `read_along`, `typewriter`, `rapid_pop`, `blur_snap`, and `pop` / `climax`
- Loudness-normalized voiceover (-14.5 LUFS), custom or synthesized lo-fi BGM,
  per-scene Micro-SFX (`sfx` / `keep_sfx_volume`), safety `alimiter`, and synced `.srt` + `.ass`

Usage:
  # 1. Generate beat-synced Thai TTS clips (requires network for edge-tts)
  python render_reel.py --manifest ep02-v2-manifest.json --tts-only

  # 2. Render polished 1080x1920 MP4 + SRT + ASS + run validation (offline)
  python render_reel.py --manifest ep02-v2-manifest.json --skip-tts

  # Or run both in one go (if network is available):
  python render_reel.py --manifest ep02-v2-manifest.json
"""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import os
import re
import shutil
import struct
import subprocess
import tempfile
import time
import wave
from pathlib import Path
from typing import Any

import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
PAXA_TTS_URL = "https://api.paxalabs.com/v1/tts"
DEFAULT_PAXA_MODEL = "paxa-tts-flash-v2"
DEFAULT_PAXA_VOICE = "kluaytod"
PAXA_ENV_PATHS = (
    Path(r"C:\Time\Project\Gundam Assemble\.env"),
    Path(r"C:\Time\Project\Affiliate Deals\video-production\.env"),
    Path(r"C:\Time\Project\Affiliate Deals\.env"),
)

ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: SubLine,Prompt SemiBold,70,&H00FFFFFF,&H000000FF,&H00000000,&H99000000,0,0,0,0,100,100,0,0,1,6.0,3.5,5,85,205,0,1
Style: SubBox,Prompt SemiBold,58,&H00FFFFFF,&H000000FF,&H440A0C10,&H440A0C10,0,0,0,0,100,100,0,0,3,16.0,0.0,5,85,205,0,1
Style: SubClimax,Kanit ExtraBold,82,&H00FFFFFF,&H000000FF,&H00000000,&HAA000000,0,0,0,0,100,100,0,0,1,6.5,4.0,5,85,205,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def resolve_path(base_dir: Path, raw_path: str) -> Path:
    p = Path(raw_path)
    return p if p.is_absolute() else (base_dir / p).resolve()


def run_ffmpeg(args: list[str]) -> str:
    cmd = [FFMPEG, "-y", *args]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\nCMD: {' '.join(cmd)}\nSTDERR:\n{res.stderr}")
    return res.stderr


def get_duration(media_path: Path) -> float:
    res = subprocess.run(
        [FFMPEG, "-i", str(media_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", res.stderr)
    if not m:
        raise RuntimeError(f"Could not parse duration for {media_path}:\n{res.stderr}")
    h, mi, s = int(m.group(1)), int(m.group(2)), float(m.group(3))
    return h * 3600 + mi * 60 + s


def load_paxa_api_key(root_dir: Path | None = None) -> str | None:
    env_val = os.environ.get("PAXA_API_KEY", "").strip()
    if env_val:
        return env_val
    candidates = ([root_dir / ".env"] if root_dir else []) + list(PAXA_ENV_PATHS)
    for env_path in candidates:
        if not env_path.exists():
            continue
        for raw_line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == "PAXA_API_KEY":
                cleaned = v.strip().strip('"').strip("'")
                if cleaned:
                    return cleaned
    return None


def convert_tags_for_paxa(text: str, style: str | None = None, use_style_tags: bool = True) -> str:
    out = text.strip()
    for pat, repl in (
        (r"<\s*short\s+pause\s*>", "[short pause]"),
        (r"<\s*long\s+pause\s*>", "[long pause]"),
        (r"<\s*pause\s*>", "[pause]"),
        (r"<\s*laughs?\s*>", "[laughs]"),
        (r"<\s*sighs?\s*>", "[sighs]"),
        (r"<\s*breath\s*>", ""),
        (r"<\s*cough\s*>", ""),
    ):
        out = re.sub(pat, repl, out, flags=re.IGNORECASE)
    out = re.sub(r"<(?!/?(?:emph|whisper)\b)[^>]+>", "", out, flags=re.IGNORECASE)
    out = re.sub(r"\s{2,}", " ", out).strip()
    if use_style_tags and style:
        cs = style.replace("[", "").replace("]", "").strip()
        if cs:
            out = f"[{cs}] {out}"
    return out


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

    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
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
        if resp.status_code == 200 and resp.content and len(resp.content) >= 512:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_bytes(resp.content)
            return resp.headers.get("x-credits-charged")
        title = ""
        try:
            body = resp.json()
            title = str(body.get("title", "") or "")
        except Exception:
            pass
        if resp.status_code == 400 and title == "tag_invalid" and not stripped_once:
            stripped_once = True
            cur_text = re.sub(r"\s{2,}", " ", re.sub(r"\[[^\]]*\]", " ", cur_text)).strip()
            continue
        if resp.status_code == 429 and retries_left > 0:
            retries_left -= 1
            ra = resp.headers.get("Retry-After", "").strip()
            wait_s = min(30, max(1, int(float(ra)))) if ra else 5
            time.sleep(wait_s)
            continue
        raise RuntimeError(f"PaxaLabs TTS HTTP {resp.status_code} {title}: {resp.text[:200]}")


async def generate_tts_clips(manifest: dict[str, Any], root_dir: Path) -> None:
    audio_dir = resolve_path(root_dir, manifest["audio_dir"])
    audio_dir.mkdir(parents=True, exist_ok=True)

    tts_engine = str(manifest.get("tts_engine", "auto") or "auto").lower()
    paxa_key = load_paxa_api_key(root_dir)
    use_paxa = tts_engine == "paxa" or (tts_engine == "auto" and bool(paxa_key))

    if use_paxa:
        if not paxa_key:
            raise RuntimeError("tts_engine='paxa' requires PAXA_API_KEY in environment or .env")
        paxa_model = str(manifest.get("paxa_model", DEFAULT_PAXA_MODEL))
        paxa_voice = str(manifest.get("paxa_voice", DEFAULT_PAXA_VOICE))
        paxa_speed = float(manifest.get("paxa_speed", 1.0))
        paxa_lang = str(manifest.get("paxa_language", "th"))
        try:
            for idx, sc in enumerate(manifest["scenes"], start=1):
                sc_id = sc.get("id", f"s{idx:02d}")
                if sc.get("audio_file"):
                    print(f"Using custom audio for {sc_id}: {sc['audio_file']}")
                    continue
                wav_path = audio_dir / f"{sc_id}.wav"
                raw_text = str(sc.get("vo_thai") or sc.get("voice_text") or "").strip()
                style = str(sc.get("vo_style", "") or "").strip() or None
                paxa_text = convert_tags_for_paxa(raw_text, style=style)
                credits = synthesize_paxa_wav(
                    paxa_key, paxa_text, paxa_voice, paxa_model, paxa_speed, paxa_lang, wav_path
                )
                print(
                    f"Generated PaxaLabs TTS: {wav_path.name} ({paxa_voice}, {wav_path.stat().st_size:,} bytes, credits={credits})"
                )
                if idx < len(manifest["scenes"]):
                    time.sleep(0.3)
            return
        except Exception as exc:
            if tts_engine == "paxa":
                raise
            print(f"PaxaLabs TTS failed ({exc}); falling back to edge-tts.")

    import edge_tts

    voice = manifest.get("voice", "th-TH-NiwatNeural")
    rate = manifest.get("rate", "+6%")
    pitch = manifest.get("pitch", "+0Hz")

    for idx, sc in enumerate(manifest["scenes"], start=1):
        sc_id = sc.get("id", f"s{idx:02d}")
        if sc.get("audio_file"):
            print(f"Using custom audio for {sc_id}: {sc['audio_file']}")
            continue
        mp3_path = audio_dir / f"{sc_id}.mp3"
        text = sc["voice_text"]
        for attempt in range(1, 4):
            try:
                communicate = edge_tts.Communicate(text, voice=voice, rate=rate, pitch=pitch)
                with open(mp3_path, "wb") as f:
                    async for chunk in communicate.stream():
                        if chunk["type"] == "audio":
                            f.write(chunk["data"])
                print(f"Generated TTS: {mp3_path.name} ({mp3_path.stat().st_size:,} bytes)")
                break
            except Exception as exc:
                print(f"Attempt {attempt} failed for {sc_id}: {exc}")
                if attempt == 3:
                    raise
                await asyncio.sleep(2)


def generate_lofi_bgm_and_whooshes(
    out_wav: Path,
    total_duration: float,
    transition_times: list[float],
    sample_rate: int = 44100,
) -> None:
    n_samples = int(math.ceil(total_duration * sample_rate))
    chords = [
        [174.61, 220.00, 261.63, 329.63],  # Fmaj7
        [164.81, 196.00, 246.94, 293.66],  # Em7
        [146.83, 174.61, 220.00, 261.63],  # Dm7
        [130.81, 164.81, 196.00, 246.94],  # Cmaj7
    ]
    chord_len = 4.0
    two_pi = 2.0 * math.pi
    seed = 1337
    frames = bytearray()
    lp = 0.0

    for i in range(n_samples):
        t = i / sample_rate
        c_idx = int(t / chord_len) % len(chords)
        ct = t % chord_len
        env = 1.0
        if ct < 0.35:
            env = ct / 0.35
        elif ct > chord_len - 0.35:
            env = (chord_len - ct) / 0.35
        trem = 0.88 + 0.12 * math.sin(two_pi * 1.8 * t)

        val = 0.0
        for f in chords[c_idx]:
            val += 0.65 * math.sin(two_pi * f * t) + 0.14 * math.sin(two_pi * 2.0 * f * t)
        val = (val / len(chords[c_idx])) * env * trem * 0.22

        bass_f = chords[c_idx][0] * 0.5
        bt = t % 2.0
        b_env = math.exp(-bt * 2.4) * min(1.0, bt / 0.03)
        val += 0.16 * math.sin(two_pi * bass_f * t) * b_env

        seed = (seed * 1664525 + 1013904223) & 0xFFFFFFFF
        white = ((seed / 0xFFFFFFFF) * 2.0) - 1.0
        lp = lp + 0.07 * (white - lp)
        whoosh = 0.0
        for tt in transition_times:
            dt = t - tt
            if -0.18 <= dt <= 0.18:
                w_env = math.cos((dt / 0.18) * (math.pi / 2.0)) ** 2
                whoosh += lp * w_env * 0.28
        val += whoosh

        if t < 0.4:
            val *= t / 0.4
        elif t > total_duration - 0.8:
            val *= max(0.0, (total_duration - t) / 0.8)

        sample = max(-1.0, min(1.0, val))
        s16 = int(sample * 32767)
        frames.extend(struct.pack("<hh", s16, s16))

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(bytes(frames))


def format_srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, rem = divmod(ms, 3600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def format_ass_time(seconds: float) -> str:
    cs = max(0, int(round(seconds * 100)))
    h, rem = divmod(cs, 360_000)
    m, rem = divmod(rem, 6_000)
    s, cs = divmod(rem, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def _strip_ass_color(chunk: str) -> str:
    return re.sub(r"\{\\c&H[0-9A-Fa-f]+&\}", "", chunk)


def _colorize_chunk(chunk: str, color_bgr: str, reset_bgr: str = "&H00FFFFFF&") -> str:
    clean = _strip_ass_color(chunk)
    parts = clean.split(r"\N")
    colored_parts = [
        f"{{\\c{color_bgr}}}{part}{{\\c{reset_bgr}}}" if part else ""
        for part in parts
    ]
    return r"\N".join(colored_parts)


def _ass_entrance_tags(anim: str, pos: tuple[int, int]) -> str:
    x, y = pos
    if anim == "frame0":
        return rf"\an5\pos({x},{y})\fscx95\fscy95\t(0,120,\fscx100\fscy100)"
    if anim == "climax":
        return rf"\an5\pos({x},{y})\fscx82\fscy82\t(0,90,\fscx110\fscy110)\t(90,180,\fscx100\fscy100)"
    if anim == "slide_up":
        return rf"\an5\move({x},{y + 20},{x},{y},0,180)"
    if anim == "blur_snap":
        return rf"\an5\pos({x},{y})\blur6\fscx94\fscy94\t(0,160,\blur0\fscx100\fscy100)"
    if anim == "none":
        return rf"\an5\pos({x},{y})"
    return rf"\an5\pos({x},{y})\fscx86\fscy86\t(0,95,\fscx107\fscy107)\t(95,190,\fscx100\fscy100)"


def ass_anim_prefix(anim: str, pos: tuple[int, int] = (480, 1215)) -> str:
    core = _ass_entrance_tags(anim, pos)
    if anim == "frame0":
        return f"{{{core}}}"
    if anim == "climax":
        return f"{{{core}\\fad(30,55)}}"
    if anim == "slide_up":
        return f"{{{core}\\fad(80,60)}}"
    if anim == "blur_snap":
        return f"{{{core}\\fad(45,60)}}"
    if anim == "none":
        return f"{{{core}\\fad(0,55)}}"
    return f"{{{core}\\fad(35,55)}}"


def write_ass_file(
    ass_path: Path,
    cues: list[dict[str, Any]],
    clip_dur: float | None = None,
    defaults: dict[str, Any] | None = None,
) -> None:
    cfg = defaults or {}
    events: list[str] = []
    for cue in cues:
        st = float(cue.get("start", 0.0))
        if cue.get("end") is not None:
            en = float(cue["end"])
        elif clip_dur is not None:
            en = max(st + 0.3, clip_dur - 0.12)
        else:
            en = st + 2.0

        style = str(cue.get("style") or cfg.get("style") or "SubLine")
        raw_pos = cue.get("pos") or cfg.get("pos") or (480, 1215)
        pos = (int(raw_pos[0]), int(raw_pos[1]))
        x, y = pos
        display_mode = str(cue.get("display_mode") or cfg.get("display_mode") or "typewriter")
        highlight_color = str(cue.get("highlight_color") or cfg.get("highlight_color") or "&H0041B8F5&")
        highlight_active = bool(
            cue["highlight_active"]
            if "highlight_active" in cue
            else cfg.get("highlight_active", True)
        )
        anim = str(cue.get("anim") or cfg.get("anim") or "pop")
        chunk_fade_ms = int(cue.get("chunk_fade_ms") or cfg.get("chunk_fade_ms") or 120)

        chunks = cue.get("chunks")
        if chunks:
            plain_weights = [max(2, len(re.sub(r"\{[^}]*\}|\\N", "", str(ch)))) for ch in chunks]
            total_w = max(1, sum(plain_weights))
            dur = max(0.35, en - st)
            typing_span = min(dur - 0.18, max(0.25, dur * 0.82)) if dur > 0.43 else dur * 0.75
            cur_t = st
            slices: list[tuple[float, float]] = []
            for m in range(len(chunks)):
                t_start = cur_t
                if m < len(chunks) - 1:
                    t_end = cur_t + typing_span * (plain_weights[m] / total_w)
                    cur_t = t_end
                else:
                    t_end = max(t_start + 0.05, en)
                slices.append((t_start, t_end))

            for m, (t_start, t_end) in enumerate(slices):
                is_first = m == 0
                is_last = m == len(chunks) - 1
                fad_tail = r"\fad(0,55)" if is_last else ""

                if display_mode == "karaoke_highlight":
                    rendered_parts = [
                        _colorize_chunk(str(ch), highlight_color)
                        if j == m
                        else _strip_ass_color(str(ch))
                        for j, ch in enumerate(chunks)
                    ]
                    if is_first and anim in ("blur_snap", "slide_up", "pop", "climax"):
                        ent = _ass_entrance_tags(anim, pos)
                        fad_head = r"\fad(45,0)" if anim == "blur_snap" else (r"\fad(60,0)" if anim == "slide_up" else r"\fad(30,0)")
                        tag = f"{{{ent}{fad_head if not is_last else fad_tail.replace('0,55', '35,55')}}}"
                    else:
                        tag = f"{{\\an5\\pos({x},{y}){fad_tail}}}"
                    events.append(
                        f"Dialogue: 0,{format_ass_time(t_start)},{format_ass_time(t_end)},{style},,0,0,0,,"
                        f"{tag}{''.join(rendered_parts)}"
                    )
                elif display_mode == "read_along":
                    spoken = "".join(str(c) for c in chunks[:m])
                    active_raw = str(chunks[m])
                    active = _colorize_chunk(active_raw, highlight_color) if highlight_active else active_raw
                    upcoming = "".join(str(c) for c in chunks[m + 1 :])
                    upcoming_tag = r"{\1a&H88&}" + upcoming if upcoming else ""
                    if is_first and anim in ("blur_snap", "slide_up", "pop", "climax"):
                        ent = _ass_entrance_tags(anim, pos)
                        fad_head = r"\fad(45,0)" if anim == "blur_snap" else (r"\fad(60,0)" if anim == "slide_up" else r"\fad(30,0)")
                        tag = f"{{{ent}{fad_head if not is_last else fad_tail.replace('0,55', '35,55')}}}"
                    else:
                        tag = f"{{\\an5\\pos({x},{y}){fad_tail}}}"
                    events.append(
                        f"Dialogue: 0,{format_ass_time(t_start)},{format_ass_time(t_end)},{style},,0,0,0,,"
                        f"{tag}{{\\1a&H00&}}{spoken}{active}{upcoming_tag}"
                    )
                elif display_mode == "rapid_pop":
                    chunk_clean = re.sub(r"^(?:\\N|\s)+", "", str(chunks[m])).strip()
                    if not chunk_clean:
                        continue
                    sub_anim = "pop" if (anim == "frame0" and not is_first) else anim
                    tag = ass_anim_prefix(sub_anim, pos)
                    events.append(
                        f"Dialogue: 0,{format_ass_time(t_start)},{format_ass_time(t_end)},{style},,0,0,0,,"
                        f"{tag}{chunk_clean}"
                    )
                elif display_mode == "soft_typewriter":
                    prev_plain = "".join(_strip_ass_color(str(c)) for c in chunks[:m])
                    cur_raw = str(chunks[m])
                    cur_plain = _strip_ass_color(cur_raw)
                    cur_colored = _colorize_chunk(cur_raw, highlight_color) if highlight_active else cur_raw
                    hidden_plain = "".join(_strip_ass_color(str(c)) for c in chunks[m + 1 :])
                    fade_out_ms = 55 if is_last else 0
                    fade_in_ms = 0 if (is_first and anim == "frame0") else chunk_fade_ms
                    t_st_str = format_ass_time(t_start)
                    t_en_str = format_ass_time(t_end)

                    if style == "SubBox":
                        if is_first:
                            fad = f"\\fad({fade_in_ms},{fade_out_ms})" if (fade_in_ms or fade_out_ms) else ""
                            hide_part = r"{\1a&HFF&}" + hidden_plain if hidden_plain else ""
                            events.append(
                                f"Dialogue: 0,{t_st_str},{t_en_str},{style},,0,0,0,,"
                                f"{{\\an5\\pos({x},{y}){fad}}}{{\\1a&H00&}}{cur_colored}{hide_part}"
                            )
                        else:
                            fad0 = f"\\fad(0,{fade_out_ms})" if fade_out_ms else ""
                            events.append(
                                f"Dialogue: 0,{t_st_str},{t_en_str},{style},,0,0,0,,"
                                f"{{\\an5\\pos({x},{y}){fad0}}}{{\\1a&H00&}}{prev_plain}{{\\1a&HFF&}}{cur_plain}{hidden_plain}"
                            )
                            hide_part = r"{\1a&HFF&}" + hidden_plain if hidden_plain else ""
                            events.append(
                                f"Dialogue: 1,{t_st_str},{t_en_str},{style},,0,0,0,,"
                                f"{{\\an5\\pos({x},{y})\\3a&HFF&\\4a&HFF&\\fad({fade_in_ms},{fade_out_ms})}}"
                                f"{{\\1a&HFF&}}{prev_plain}{{\\1a&H00&}}{cur_colored}{hide_part}"
                            )
                    else:
                        if is_first:
                            base_ent = _ass_entrance_tags("climax", pos) if anim == "climax" else rf"\an5\pos({x},{y})"
                            fad = f"\\fad({fade_in_ms},{fade_out_ms})" if (fade_in_ms or fade_out_ms) else ""
                            hide_part = r"{\alpha&HFF&}" + hidden_plain if hidden_plain else ""
                            events.append(
                                f"Dialogue: 0,{t_st_str},{t_en_str},{style},,0,0,0,,"
                                f"{{{base_ent}{fad}}}{cur_colored}{hide_part}"
                            )
                        else:
                            fad0 = f"\\fad(0,{fade_out_ms})" if fade_out_ms else ""
                            events.append(
                                f"Dialogue: 0,{t_st_str},{t_en_str},{style},,0,0,0,,"
                                f"{{\\an5\\pos({x},{y}){fad0}}}{prev_plain}{{\\alpha&HFF&}}{cur_plain}{hidden_plain}"
                            )
                            hide_part = r"{\alpha&HFF&}" + hidden_plain if hidden_plain else ""
                            events.append(
                                f"Dialogue: 1,{t_st_str},{t_en_str},{style},,0,0,0,,"
                                f"{{\\an5\\pos({x},{y})\\fad({fade_in_ms},{fade_out_ms})}}"
                                f"{{\\alpha&HFF&}}{prev_plain}{{\\alpha&H00&}}{cur_colored}{hide_part}"
                            )
                else:  # "typewriter" (default)
                    visible = "".join(str(c) for c in chunks[: m + 1])
                    hidden = "".join(str(c) for c in chunks[m + 1 :])
                    hide_tag = r"{\alpha&HFF&}" + hidden if hidden else ""
                    events.append(
                        f"Dialogue: 0,{format_ass_time(t_start)},{format_ass_time(t_end)},{style},,0,0,0,,"
                        f"{{\\an5\\pos({x},{y}){fad_tail}}}{visible}{hide_tag}"
                    )
        else:
            tag = ass_anim_prefix(anim, pos)
            ass_text = str(cue["ass_text"])
            events.append(
                f"Dialogue: 0,{format_ass_time(st)},{format_ass_time(en)},{style},,0,0,0,,{tag}{ass_text}"
            )
    ass_path.write_text(ASS_HEADER + "\n".join(events) + "\n", encoding="utf-8-sig")


def build_zoompan_expr(motion: str, n_frames: int) -> str:
    if motion == "zoom_out_slow":
        return f"1.07-0.07*(on/{n_frames})"
    if motion == "zoom_in_hold":
        hold_frames = max(1, min(n_frames, 180))
        return f"min(1.07,1.0+0.07*(on/{hold_frames}))"
    if motion == "zoom_in_gentle":
        return f"1.0+0.05*(on/{n_frames})"
    if motion == "zoom_in_punch":
        return f"1.0+0.09*(on/{n_frames})"
    if motion == "zoom_in_calm":
        return f"1.0+0.045*(on/{n_frames})"
    return f"1.0+0.07*(on/{n_frames})"


def build_base_video_filter(
    src_dur: float,
    clip_dur_exact: float,
    fps: int,
    blur_backdrop: bool,
    fit_mode: str = "cover",
    max_slow: float = 1.65,
) -> tuple[str, str]:
    """Return filter string producing `[vbase]` using ONE-WAY play-once + hold last frame (NEVER ping-pong)."""
    ratio = clip_dur_exact / max(0.1, src_dur)
    grade = "eq=contrast=1.04:saturation=1.06:brightness=0.01"
    if blur_backdrop:
        grade = f"{grade},gblur=sigma=8,eq=brightness=-0.10"

    if fit_mode == "bezel_16x9":
        geom = (
            "scale=1080:608:force_original_aspect_ratio=decrease:flags=lanczos,"
            "pad=1080:1920:(ow-iw)/2:472+(608-ih)/2:color=#07161C"
        )
    else:
        geom = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"

    if ratio <= max_slow:
        flt = (
            f"[0:v]setpts={ratio:.6f}*PTS,"
            f"{geom},fps={fps},setsar=1,{grade},"
            f"trim=duration={clip_dur_exact:.4f},setpts=PTS-STARTPTS[vbase]"
        )
        return flt, f"{ratio:.2f}x"

    played_dur = src_dur * max_slow
    pad_dur = max(0.5, clip_dur_exact - played_dur + 1.0)
    flt = (
        f"[0:v]setpts={max_slow:.6f}*PTS,"
        f"{geom},fps={fps},setsar=1,{grade},"
        f"tpad=stop_mode=clone:stop_duration={pad_dur:.4f},"
        f"trim=duration={clip_dur_exact:.4f},setpts=PTS-STARTPTS[vbase]"
    )
    return flt, f"play-once({max_slow:.2f}x)+hold"


def render_scene_clip(
    idx: int,
    sc: dict[str, Any],
    root_dir: Path,
    clip_dur_exact: float,
    fps: int,
    out_clip: Path,
    tmp_dir: Path,
    fonts_dir: str,
    ass_defaults: dict[str, Any] | None = None,
) -> tuple[float, str]:
    blur = bool(sc.get("blur_backdrop", False))
    fit_mode = str(sc.get("fit_mode", "cover"))
    grade = "eq=contrast=1.04:saturation=1.06:brightness=0.01"
    if blur:
        grade = f"{grade},gblur=sigma=8,eq=brightness=-0.10"

    n_frames = max(1, int(round(clip_dur_exact * fps)))

    if sc.get("image") or sc.get("png"):
        raw_img = sc.get("image") or sc["png"]
        src_media = resolve_path(root_dir, raw_img)
        if not src_media.exists():
            raise FileNotFoundError(f"Missing scene image: {src_media}")
        z_expr = build_zoompan_expr(str(sc.get("motion", "zoom_in_slow")), n_frames)
        if fit_mode == "bezel_16x9":
            vbase_flt = (
                f"[0:v]scale=2160:1216:force_original_aspect_ratio=decrease:flags=lanczos,"
                f"pad=2160:1216:(ow-iw)/2:(oh-ih)/2:color=#07161C,"
                f"zoompan=z='{z_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
                f"d={n_frames}:s=1080x608:fps={fps},setsar=1,{grade},"
                f"pad=1080:1920:0:472:color=#07161C,"
                f"trim=duration={clip_dur_exact:.4f},setpts=PTS-STARTPTS[vbase]"
            )
            mode_tag = "ken-burns-bezel"
        else:
            vbase_flt = (
                f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,"
                f"crop=2160:3840,"
                f"zoompan=z='{z_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
                f"d={n_frames}:s=1080x1920:fps={fps},setsar=1,{grade},"
                f"trim=duration={clip_dur_exact:.4f},setpts=PTS-STARTPTS[vbase]"
            )
            mode_tag = "ken-burns"
        src_dur = clip_dur_exact
    else:
        src_media = resolve_path(root_dir, sc["video"])
        if not src_media.exists():
            raise FileNotFoundError(f"Missing scene video: {src_media}")
        src_dur = get_duration(src_media)
        vbase_flt, mode_tag = build_base_video_filter(
            src_dur,
            clip_dur_exact,
            fps,
            blur,
            fit_mode=fit_mode,
            max_slow=float(sc.get("max_slow", 1.65)),
        )
        if fit_mode == "bezel_16x9":
            mode_tag = f"{mode_tag}+bezel"

    inputs: list[str] = ["-i", str(src_media)]
    next_idx = 1
    parts: list[str] = [vbase_flt]
    cur_v = "[vbase]"

    if fit_mode == "bezel_16x9":
        bezel_raw = str(sc.get("bezel_png") or "assets/overlays/mecha-tech-bezel-9x16.png")
        bezel_path = resolve_path(root_dir, bezel_raw)
        if not bezel_path.exists():
            raise FileNotFoundError(f"Missing bezel PNG: {bezel_path}")
        inputs.extend(["-loop", "1", "-t", f"{clip_dur_exact:.4f}", "-i", str(bezel_path)])
        bezel_idx = next_idx
        next_idx += 1
        parts.append(f"[{bezel_idx}:v]format=rgba[vbezelframe]")
        parts.append(f"{cur_v}[vbezelframe]overlay=0:0:shortest=1:format=auto[vbezel]")
        cur_v = "[vbezel]"

    ass_flt = ""
    if sc.get("ass_subs"):
        sc_id = sc.get("id", f"s{idx:02d}")
        scene_ass = tmp_dir / f"{sc_id}_subs.ass"
        write_ass_file(scene_ass, sc["ass_subs"], clip_dur=clip_dur_exact, defaults=ass_defaults)
        ass_esc = scene_ass.resolve().as_posix().replace(":", r"\:")
        fonts_esc = fonts_dir.replace("\\", "/").replace(":", r"\:")
        ass_flt = f",ass=filename='{ass_esc}':fontsdir='{fonts_esc}'"

    default_mode = "frame0_instant" if idx == 1 else "slide_up"
    mode = sc.get("overlay_mode", default_mode)

    if mode in ("beat_cards", "phrase_subs") and sc.get("overlays"):
        overlays = sc["overlays"]
        is_phrase = mode == "phrase_subs"
        xf = 0.10 if is_phrase else 0.15
        for i, ov in enumerate(overlays, start=1):
            ov_path = resolve_path(root_dir, ov["path"])
            if not ov_path.exists():
                raise FileNotFoundError(f"Missing overlay: {ov_path}")
            inputs.extend(["-loop", "1", "-t", f"{clip_dur_exact:.4f}", "-i", str(ov_path)])
            ov_idx = next_idx
            next_idx += 1

            st = float(ov["start"])
            en = float(ov["end"]) if ov["end"] is not None else clip_dur_exact
            ov_lbl = f"[ov{i}]"
            next_v = "[vout]" if i == len(overlays) else f"[vm{i}]"

            fades: list[str] = []
            if i == 1:
                if not sc.get("frame0_instant") and idx != 1:
                    d_in = 0.14 if sc.get("id") == "s06" else (0.18 if is_phrase else 0.20)
                    fades.append(f"fade=t=in:st=0:d={d_in:.2f}:alpha=1")
            else:
                fades.append(f"fade=t=in:st={max(0.0, st - xf):.4f}:d={xf:.2f}:alpha=1")

            if i < len(overlays):
                fades.append(f"fade=t=out:st={max(0.0, en - xf):.4f}:d={xf:.2f}:alpha=1")
            else:
                fades.append(f"fade=t=out:st={max(0.0, clip_dur_exact - 0.15):.4f}:d=0.13:alpha=1")

            parts.append(f"[{ov_idx}:v]format=rgba,{','.join(fades)}{ov_lbl}")
            tail_fmt = f"{ass_flt},format=yuv420p" if i == len(overlays) else ""
            parts.append(f"{cur_v}{ov_lbl}overlay=0:0:shortest=1:format=auto{tail_fmt}{next_v}")
            cur_v = next_v

        run_ffmpeg(
            [
                *inputs,
                "-filter_complex",
                ";".join(parts),
                "-map",
                "[vout]",
                "-an",
                "-t",
                f"{clip_dur_exact:.4f}",
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "17",
                "-pix_fmt",
                "yuv420p",
                str(out_clip),
            ]
        )
        return src_dur, mode_tag

    if sc.get("overlay"):
        ov_path = resolve_path(root_dir, sc["overlay"])
        if not ov_path.exists():
            raise FileNotFoundError(f"Missing overlay: {ov_path}")
        inputs.extend(["-loop", "1", "-t", f"{clip_dur_exact:.4f}", "-i", str(ov_path)])
        ov_idx = next_idx
        next_idx += 1

        out_start = max(0.0, clip_dur_exact - 0.15)
        if mode == "frame0_instant":
            ov_filter = f"[{ov_idx}:v]format=rgba,fade=t=out:st={out_start:.4f}:d=0.13:alpha=1[ov]"
            ov_y = "0"
        elif mode == "climax_pop":
            ov_filter = (
                f"[{ov_idx}:v]format=rgba,"
                f"fade=t=in:st=0:d=0.14:alpha=1,"
                f"fade=t=out:st={out_start:.4f}:d=0.13:alpha=1[ov]"
            )
            ov_y = "if(lt(t,0.16),16*(1-t/0.16)*(1-t/0.16),0)"
        else:  # slide_up (200-230ms snappy motion)
            ov_filter = (
                f"[{ov_idx}:v]format=rgba,"
                f"fade=t=in:st=0:d=0.20:alpha=1,"
                f"fade=t=out:st={out_start:.4f}:d=0.13:alpha=1[ov]"
            )
            ov_y = "if(lt(t,0.23),14*(1-t/0.23)*(1-t/0.23),0)"

        parts.append(ov_filter)
        parts.append(
            f"{cur_v}[ov]overlay=x=0:y='{ov_y}':eval=frame:shortest=1:format=auto{ass_flt},format=yuv420p[vout]"
        )
        run_ffmpeg(
            [
                *inputs,
                "-filter_complex",
                ";".join(parts),
                "-map",
                "[vout]",
                "-an",
                "-t",
                f"{clip_dur_exact:.4f}",
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "17",
                "-pix_fmt",
                "yuv420p",
                str(out_clip),
            ]
        )
        return src_dur, mode_tag

    # No PNG overlay (pure footage/image or bezel + optional `.ass` captions)
    parts.append(f"{cur_v}null{ass_flt},format=yuv420p[vout]")
    run_ffmpeg(
        [
            *inputs,
            "-filter_complex",
            ";".join(parts),
            "-map",
            "[vout]",
            "-an",
            "-t",
            f"{clip_dur_exact:.4f}",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "17",
            "-pix_fmt",
            "yuv420p",
            str(out_clip),
        ]
    )
    return src_dur, mode_tag


def render_video(manifest: dict[str, Any], root_dir: Path) -> None:
    fps = int(manifest.get("fps", 30))
    xfade_dur = float(manifest.get("xfade_duration", 0.20))
    gap_between = float(manifest.get("gap_between", 0.14))
    tail_pad = float(manifest.get("tail_pad", 0.30))
    bgm_volume = float(manifest.get("bgm_volume", 0.14))
    fonts_dir = str(manifest.get("fonts_dir", "assets/fonts"))
    ass_defaults = manifest.get("ass_defaults") or {}
    audio_dir = resolve_path(root_dir, manifest["audio_dir"])
    final_mp4 = resolve_path(root_dir, manifest["output_mp4"])
    final_srt = resolve_path(root_dir, manifest["output_srt"])
    final_mp4.parent.mkdir(parents=True, exist_ok=True)
    final_srt.parent.mkdir(parents=True, exist_ok=True)

    scenes = manifest["scenes"]
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_reel_render_"))
    try:
        trimmed_wavs: list[Path] = []
        raw_durs: list[float] = []

        for idx, sc in enumerate(scenes, start=1):
            sc_id = sc.get("id", f"s{idx:02d}")
            if sc.get("audio_file"):
                src_audio = resolve_path(root_dir, sc["audio_file"])
            else:
                wav_cand = audio_dir / f"{sc_id}.wav"
                mp3_cand = audio_dir / f"{sc_id}.mp3"
                src_audio = wav_cand if wav_cand.exists() else mp3_cand
            if not src_audio.exists():
                raise FileNotFoundError(f"Missing audio for scene {sc_id}: {src_audio}")

            wav_out = tmp_dir / f"s{idx:02d}_trim.wav"
            run_ffmpeg(
                [
                    "-i",
                    str(src_audio),
                    "-af",
                    "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,"
                    "areverse,"
                    "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,"
                    "areverse",
                    "-ar",
                    "44100",
                    "-ac",
                    "2",
                    str(wav_out),
                ]
            )
            dur = get_duration(wav_out)
            trimmed_wavs.append(wav_out)
            raw_durs.append(dur)
            print(f"Scene {idx} ({sc_id}) trimmed audio: {dur:.2f}s")

        scene_slots = [
            d + (tail_pad if idx == len(raw_durs) - 1 else gap_between)
            for idx, d in enumerate(raw_durs)
        ]
        total_audio_dur = sum(scene_slots)
        starts: list[float] = []
        cur = 0.0
        for slot in scene_slots:
            starts.append(cur)
            cur += slot
        transition_times = starts[1:]

        gap_wav = tmp_dir / "gap.wav"
        tail_wav = tmp_dir / "tail.wav"
        run_ffmpeg(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{gap_between:.3f}", str(gap_wav)])
        run_ffmpeg(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{tail_pad:.3f}", str(tail_wav)])

        concat_list = tmp_dir / "audio_concat.txt"
        concat_lines = []
        for idx, w in enumerate(trimmed_wavs):
            concat_lines.append(f"file '{w.as_posix()}'")
            concat_lines.append(
                f"file '{(gap_wav if idx < len(trimmed_wavs) - 1 else tail_wav).as_posix()}'"
            )
        concat_list.write_text("\n".join(concat_lines), encoding="utf-8")

        vo_master = tmp_dir / "vo_master.wav"
        run_ffmpeg(
            [
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_list),
                "-af",
                "highpass=f=75,acompressor=threshold=-16dB:ratio=2.5:attack=10:release=80,loudnorm=I=-14.5:TP=-1.5:LRA=8",
                "-ar",
                "44100",
                "-ac",
                "2",
                str(vo_master),
            ]
        )

        bgm_wav = tmp_dir / "bgm_lofi.wav"
        bgm_src = resolve_path(root_dir, manifest["bgm_file"]) if manifest.get("bgm_file") else None
        if bgm_src and bgm_src.exists():
            run_ffmpeg(
                [
                    "-stream_loop",
                    "-1",
                    "-i",
                    str(bgm_src),
                    "-af",
                    f"atrim=0:{total_audio_dur:.4f},"
                    f"afade=t=in:st=0:d=0.35,"
                    f"afade=t=out:st={max(0.0, total_audio_dur - 0.75):.4f}:d=0.75",
                    "-ar",
                    "44100",
                    "-ac",
                    "2",
                    str(bgm_wav),
                ]
            )
            print(f"Using BGM file: {bgm_src.name} (trimmed to {total_audio_dur:.2f}s)")
        else:
            generate_lofi_bgm_and_whooshes(bgm_wav, total_audio_dur, transition_times)

        # Collect Micro-SFX (`sfx` list or legacy `keep_sfx_volume`)
        sfx_cues: list[tuple[Path, int, float]] = []
        for idx, sc in enumerate(scenes):
            for sfx in sc.get("sfx", []):
                sfx_path = resolve_path(root_dir, sfx["file"])
                if not sfx_path.exists():
                    raise FileNotFoundError(f"Missing SFX: {sfx_path}")
                delay_ms = max(0, int(round((starts[idx] + float(sfx.get("offset", 0.0))) * 1000)))
                sfx_cues.append((sfx_path, delay_ms, float(sfx.get("volume", 0.16))))

            sfx_vol = float(sc.get("keep_sfx_volume", 0.0) or 0.0)
            if sfx_vol > 0 and sc.get("video"):
                src_video = resolve_path(root_dir, sc["video"])
                probe = subprocess.run(
                    [FFMPEG, "-i", str(src_video)],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                ).stderr
                if "Audio:" in probe:
                    sfx_wav = tmp_dir / f"sfx_{idx + 1:02d}.wav"
                    slot_dur = scene_slots[idx]
                    run_ffmpeg(
                        [
                            "-i",
                            str(src_video),
                            "-vn",
                            "-af",
                            f"apad=whole_dur={slot_dur:.3f},atrim=0:{slot_dur:.3f},afade=t=in:st=0:d=0.15,afade=t=out:st={max(0.0, slot_dur - 0.25):.3f}:d=0.25",
                            "-ar",
                            "44100",
                            "-ac",
                            "2",
                            str(sfx_wav),
                        ]
                    )
                    sfx_cues.append((sfx_wav, int(round(starts[idx] * 1000)), sfx_vol))

        mix_inputs = ["-i", str(vo_master), "-i", str(bgm_wav)]
        mix_filters = [
            "[0:a]volume=1.0[vo]",
            f"[1:a]volume={bgm_volume:.3f}[bg]",
        ]
        mix_labels = ["[vo]", "[bg]"]

        for s_idx, (sfx_path, delay_ms, vol) in enumerate(sfx_cues, start=2):
            mix_inputs.extend(["-i", str(sfx_path)])
            lbl = f"[sfx{s_idx}]"
            mix_filters.append(f"[{s_idx}:a]volume={vol:.3f},adelay={delay_ms}|{delay_ms}{lbl}")
            mix_labels.append(lbl)

        mix_filters.append(
            f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0:normalize=0,"
            f"alimiter=limit=0.85:attack=5:release=50:level=false[out]"
        )

        mixed_audio = tmp_dir / "mixed_audio.m4a"
        run_ffmpeg(
            [
                *mix_inputs,
                "-filter_complex",
                ";".join(mix_filters),
                "-map",
                "[out]",
                "-ar",
                "44100",
                "-ac",
                "2",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                str(mixed_audio),
            ]
        )

        scene_mp4s: list[Path] = []
        clip_durs: list[float] = []
        for idx, sc in enumerate(scenes, start=1):
            clip_dur = scene_slots[idx - 1] + (xfade_dur if idx < len(scenes) else 0.0)
            n_frames = max(1, int(round(clip_dur * fps)))
            clip_dur_exact = n_frames / fps
            clip_durs.append(clip_dur_exact)
            out_clip = tmp_dir / f"scene_{idx:02d}.mp4"
            src_dur, mode_tag = render_scene_clip(
                idx, sc, root_dir, clip_dur_exact, fps, out_clip, tmp_dir, fonts_dir, ass_defaults=ass_defaults
            )
            scene_mp4s.append(out_clip)
            print(f"Rendered Scene {idx} ({sc.get('id', idx)}): {src_dur:.2f}s -> {clip_dur_exact:.2f}s ({mode_tag})")

        inputs = []
        for mp4 in scene_mp4s:
            inputs.extend(["-i", str(mp4)])
        inputs.extend(["-i", str(mixed_audio)])

        if len(scene_mp4s) == 1:
            run_ffmpeg(
                [
                    *inputs,
                    "-map",
                    "0:v",
                    "-map",
                    "1:a",
                    "-c:v",
                    "copy",
                    "-c:a",
                    "copy",
                    "-movflags",
                    "+faststart",
                    "-shortest",
                    str(final_mp4),
                ]
            )
        else:
            filter_parts = []
            prev_label = "[0:v]"
            offset = clip_durs[0] - xfade_dur
            for i in range(1, len(scene_mp4s)):
                out_label = f"[v{i}]" if i < len(scene_mp4s) - 1 else "[vout]"
                trans = scenes[i - 1].get("transition_after", "fade")
                filter_parts.append(
                    f"{prev_label}[{i}:v]xfade=transition={trans}:duration={xfade_dur:.3f}:offset={offset:.4f}{out_label}"
                )
                prev_label = out_label
                if i < len(scene_mp4s) - 1:
                    offset += clip_durs[i] - xfade_dur

            run_ffmpeg(
                [
                    *inputs,
                    "-filter_complex",
                    ";".join(filter_parts),
                    "-map",
                    "[vout]",
                    "-map",
                    f"{len(scene_mp4s)}:a",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "medium",
                    "-crf",
                    "17",
                    "-pix_fmt",
                    "yuv420p",
                    "-movflags",
                    "+faststart",
                    "-c:a",
                    "copy",
                    "-shortest",
                    str(final_mp4),
                ]
            )

        srt_lines = []
        combined_ass_cues: list[dict[str, Any]] = []
        cue_idx = 1
        for idx, sc in enumerate(scenes, start=1):
            base_st = starts[idx - 1]
            vo_dur = raw_durs[idx - 1]
            ass_cues = sc.get("ass_subs") or []
            overlays = sc.get("overlays") or []
            if ass_cues:
                for cue in ass_cues:
                    rel_st = float(cue.get("start", 0.0))
                    rel_en = float(cue["end"]) if cue.get("end") is not None else vo_dur
                    rel_en = min(vo_dur, rel_en)
                    if rel_en <= rel_st:
                        rel_en = min(vo_dur, rel_st + 0.5)
                    txt = cue.get("text") or sc.get("caption") or sc.get("voice_text", "")
                    srt_lines.append(
                        f"{cue_idx}\n{format_srt_time(base_st + rel_st)} --> {format_srt_time(base_st + rel_en)}\n{txt}\n"
                    )
                    combined_cue: dict[str, Any] = {
                        "start": base_st + rel_st,
                        "end": base_st + rel_en,
                        "ass_text": cue.get("ass_text", ""),
                        "chunks": cue.get("chunks"),
                    }
                    for opt_key in ("anim", "style", "display_mode", "highlight_color", "highlight_active", "chunk_fade_ms", "pos"):
                        if opt_key in cue:
                            combined_cue[opt_key] = cue[opt_key]
                    combined_ass_cues.append(combined_cue)
                    cue_idx += 1
            elif overlays and any(ov.get("text") for ov in overlays):
                for ov in overlays:
                    rel_st = float(ov.get("start", 0.0))
                    rel_en = float(ov["end"]) if ov.get("end") is not None else vo_dur
                    rel_en = min(vo_dur, rel_en)
                    if rel_en <= rel_st:
                        rel_en = min(vo_dur, rel_st + 0.5)
                    txt = ov.get("text") or sc.get("caption") or sc.get("voice_text", "")
                    srt_lines.append(
                        f"{cue_idx}\n{format_srt_time(base_st + rel_st)} --> {format_srt_time(base_st + rel_en)}\n{txt}\n"
                    )
                    cue_idx += 1
            else:
                caption = sc.get("caption") or sc.get("voice_text", "")
                srt_lines.append(
                    f"{cue_idx}\n{format_srt_time(base_st)} --> {format_srt_time(base_st + vo_dur)}\n{caption}\n"
                )
                cue_idx += 1
        final_srt.write_text("\n".join(srt_lines), encoding="utf-8")
        if combined_ass_cues:
            final_ass = final_srt.with_suffix(".ass")
            write_ass_file(final_ass, combined_ass_cues, defaults=ass_defaults)
            print(f"ASS: {final_ass}")

        # Stream & loudness verification
        check = subprocess.run(
            [FFMPEG, "-i", str(final_mp4), "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        print("\n=== FINAL RENDER VERIFICATION ===")
        print(f"MP4: {final_mp4} ({final_mp4.stat().st_size:,} bytes)")
        print(f"SRT: {final_srt}")
        for line in check.stderr.splitlines():
            if any(k in line for k in ("Duration:", "Stream #0:", "mean_volume", "max_volume")):
                print(" ", line.strip())
        print("Exact beat-synced scene timings:")
        for idx, slot in enumerate(scene_slots, start=1):
            print(f"  Scene {idx}: {slot:.2f}s (starts at {starts[idx - 1]:.2f}s)")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a beat-synced 9:16 Gundam Assemble Reel.")
    parser.add_argument("--manifest", required=True, help="Path to episode JSON manifest.")
    parser.add_argument("--root", default=".", help="Project root for resolving relative manifest paths.")
    parser.add_argument("--tts-only", action="store_true", help="Only generate edge-tts scene clips.")
    parser.add_argument("--skip-tts", action="store_true", help="Skip TTS generation and render MP4/SRT/ASS.")
    args = parser.parse_args()

    manifest_path = Path(args.manifest).resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    root_dir = Path(args.root).resolve()

    if not args.skip_tts:
        asyncio.run(generate_tts_clips(manifest, root_dir))
    if not args.tts_only:
        render_video(manifest, root_dir)


if __name__ == "__main__":
    main()
