"""
Local $0 1080x1920 30fps Renderer for EP 02 V2 (ST01-U04 Char's Zaku II).

Features:
- Uses pre-trimmed Thai VO WAVs (`v2_s01_trim.wav`..`v2_s06_trim.wav`)
- Loudness-normalized VO (-14.5 LUFS) + synthesized lo-fi chord BGM (-17 dB) + Micro-SFX + alimiter safety
- Smooth ping-pong retiming for short clips (S01, S06) -> zero static freeze-frames, zero pose drift
- Subtle cohesive color grade across scenes + blurred backdrop on S04 card spotlight
- Frame-0 instant hook on S01, 150-250ms snappy micro slide-ups on S02/S03/S05,
  beat-synced 3-card cross-dissolves on S04, and 5f punch-in on S06
- Outputs 1080x1920 H.264 MP4 + synced Thai SRT
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import struct
import subprocess
import tempfile
import wave
from pathlib import Path
from typing import Any

import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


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


def generate_lofi_bgm(out_wav: Path, total_duration: float, sample_rate: int = 44100) -> None:
    n_samples = int(math.ceil(total_duration * sample_rate))
    chords = [
        [174.61, 220.00, 261.63, 329.63],  # Fmaj7
        [164.81, 196.00, 246.94, 293.66],  # Em7
        [146.83, 174.61, 220.00, 261.63],  # Dm7
        [130.81, 164.81, 196.00, 246.94],  # Cmaj7
    ]
    chord_len = 4.0
    two_pi = 2.0 * math.pi
    frames = bytearray()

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

        if t < 0.35:
            val *= t / 0.35
        elif t > total_duration - 0.75:
            val *= max(0.0, (total_duration - t) / 0.75)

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


ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: SubLine,Prompt SemiBold,62,&H00FFFFFF,&H000000FF,&H00000000,&H99000000,0,0,0,0,100,100,0,0,1,5.0,3.0,5,85,205,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ass_anim_prefix(anim: str) -> str:
    if anim == "frame0":
        return r"{\an5\pos(480,1215)\fscx95\fscy95\t(0,120,\fscx100\fscy100)}"
    if anim == "climax":
        return r"{\an5\pos(480,1215)\fscx82\fscy82\t(0,90,\fscx110\fscy110)\t(90,180,\fscx100\fscy100)\fad(30,55)}"
    return r"{\an5\pos(480,1215)\fscx86\fscy86\t(0,95,\fscx107\fscy107)\t(95,190,\fscx100\fscy100)\fad(35,55)}"


def write_ass_file(ass_path: Path, cues: list[dict[str, Any]], clip_dur: float | None = None) -> None:
    events: list[str] = []
    for cue in cues:
        st = float(cue.get("start", 0.0))
        if cue.get("end") is not None:
            en = float(cue["end"])
        elif clip_dur is not None:
            en = max(st + 0.3, clip_dur - 0.12)
        else:
            en = st + 2.0

        chunks = cue.get("chunks")
        if chunks:
            plain_weights = [max(2, len(re.sub(r"\{[^}]*\}|\\N", "", str(ch)))) for ch in chunks]
            total_w = max(1, sum(plain_weights))
            dur = max(0.35, en - st)
            typing_span = min(dur - 0.18, max(0.25, dur * 0.82)) if dur > 0.43 else dur * 0.75
            cur_t = st
            for m in range(len(chunks)):
                t_start = cur_t
                if m < len(chunks) - 1:
                    t_end = cur_t + typing_span * (plain_weights[m] / total_w)
                    cur_t = t_end
                else:
                    t_end = max(t_start + 0.05, en)
                visible = "".join(str(c) for c in chunks[: m + 1])
                hidden = "".join(str(c) for c in chunks[m + 1 :])
                fad_tag = r"\fad(0,55)" if m == len(chunks) - 1 else ""
                hide_tag = r"{\alpha&HFF&}" + hidden if hidden else ""
                events.append(
                    f"Dialogue: 0,{format_ass_time(t_start)},{format_ass_time(t_end)},SubLine,,0,0,0,,"
                    f"{{\\an5\\pos(480,1215){fad_tag}}}{visible}{hide_tag}"
                )
        else:
            tag = ass_anim_prefix(str(cue.get("anim", "pop")))
            ass_text = str(cue["ass_text"])
            events.append(
                f"Dialogue: 0,{format_ass_time(st)},{format_ass_time(en)},SubLine,,0,0,0,,{tag}{ass_text}"
            )
    ass_path.write_text(ASS_HEADER + "\n".join(events) + "\n", encoding="utf-8-sig")


def build_base_video_filter(src_dur: float, clip_dur_exact: float, fps: int, blur_backdrop: bool) -> tuple[str, bool]:
    """Return filter string producing `[vbase]` (uses ping-pong when stretch > 1.56x)."""
    ratio = clip_dur_exact / max(0.1, src_dur)
    grade = "eq=contrast=1.04:saturation=1.06:brightness=0.01"
    if blur_backdrop:
        grade = f"{grade},gblur=sigma=8,eq=brightness=-0.10"

    if ratio <= 1.56:
        flt = (
            f"[0:v]setpts={ratio:.6f}*PTS,"
            f"scale=1080:1920:force_original_aspect_ratio=increase,"
            f"crop=1080:1920,fps={fps},setsar=1,{grade},"
            f"trim=duration={clip_dur_exact:.4f},setpts=PTS-STARTPTS[vbase]"
        )
        return flt, False

    flt = (
        f"[0:v]setpts=1.45*PTS,"
        f"scale=1080:1920:force_original_aspect_ratio=increase,"
        f"crop=1080:1920,fps={fps},setsar=1,{grade},"
        f"split[vf][vr];"
        f"[vr]reverse,setpts=PTS-STARTPTS[vrev];"
        f"[vf][vrev]concat=n=2:v=1:a=0,"
        f"trim=duration={clip_dur_exact:.4f},setpts=PTS-STARTPTS[vbase]"
    )
    return flt, True


def render_scene_clip(
    sc: dict[str, Any],
    root_dir: Path,
    clip_dur_exact: float,
    fps: int,
    out_clip: Path,
    tmp_dir: Path,
) -> tuple[float, str]:
    blur = bool(sc.get("blur_backdrop", False))
    if sc.get("image"):
        src_media = resolve_path(root_dir, sc["image"])
        if not src_media.exists():
            raise FileNotFoundError(f"Missing scene image: {src_media}")
        n_frames = max(1, int(round(clip_dur_exact * fps)))
        grade = "eq=contrast=1.04:saturation=1.06:brightness=0.01"
        if blur:
            grade = f"{grade},gblur=sigma=8,eq=brightness=-0.10"
        vbase_flt = (
            f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop=2160:3840,"
            f"zoompan=z='1.0+0.07*(on/{n_frames})':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={n_frames}:s=1080x1920:fps={fps},setsar=1,{grade},"
            f"trim=duration={clip_dur_exact:.4f},setpts=PTS-STARTPTS[vbase]"
        )
        src_dur = clip_dur_exact
        mode_tag = "ken-burns"
    else:
        src_media = resolve_path(root_dir, sc["video"])
        if not src_media.exists():
            raise FileNotFoundError(f"Missing scene video: {src_media}")
        src_dur = get_duration(src_media)
        vbase_flt, used_pingpong = build_base_video_filter(src_dur, clip_dur_exact, fps, blur)
        mode_tag = "ping-pong" if used_pingpong else f"{clip_dur_exact / src_dur:.2f}x"

    ass_flt = ""
    if sc.get("ass_subs"):
        scene_ass = tmp_dir / f"{sc['id']}_subs.ass"
        write_ass_file(scene_ass, sc["ass_subs"], clip_dur=clip_dur_exact)
        ass_esc = scene_ass.resolve().as_posix().replace(":", r"\:")
        ass_flt = f",ass=filename='{ass_esc}':fontsdir=assets/fonts"

    mode = sc.get("overlay_mode", "slide_up")

    if mode in ("beat_cards", "phrase_subs"):
        overlays = sc["overlays"]
        is_phrase = mode == "phrase_subs"
        xf = 0.10 if is_phrase else 0.15
        inputs = ["-i", str(src_media)]
        for ov in overlays:
            ov_path = resolve_path(root_dir, ov["path"])
            if not ov_path.exists():
                raise FileNotFoundError(f"Missing overlay: {ov_path}")
            inputs.extend(["-loop", "1", "-t", f"{clip_dur_exact:.4f}", "-i", str(ov_path)])

        parts = [vbase_flt]
        cur_v = "[vbase]"
        for i, ov in enumerate(overlays, start=1):
            st = float(ov["start"])
            en = float(ov["end"]) if ov["end"] is not None else clip_dur_exact
            ov_lbl = f"[ov{i}]"
            next_v = "[vout]" if i == len(overlays) else f"[vm{i}]"

            fades: list[str] = []
            if i == 1:
                if not sc.get("frame0_instant"):
                    d_in = 0.14 if sc.get("id") == "s06" else (0.18 if is_phrase else 0.20)
                    fades.append(f"fade=t=in:st=0:d={d_in:.2f}:alpha=1")
            else:
                fades.append(f"fade=t=in:st={max(0.0, st - xf):.4f}:d={xf:.2f}:alpha=1")

            if i < len(overlays):
                fades.append(f"fade=t=out:st={max(0.0, en - xf):.4f}:d={xf:.2f}:alpha=1")
            else:
                fades.append(f"fade=t=out:st={max(0.0, clip_dur_exact - 0.15):.4f}:d=0.13:alpha=1")

            parts.append(f"[{i}:v]format=rgba,{','.join(fades)}{ov_lbl}")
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

    ov_path = resolve_path(root_dir, sc["overlay"])
    if not ov_path.exists():
        raise FileNotFoundError(f"Missing overlay: {ov_path}")

    out_start = max(0.0, clip_dur_exact - 0.15)
    if mode == "frame0_instant":
        ov_filter = f"[1:v]format=rgba,fade=t=out:st={out_start:.4f}:d=0.13:alpha=1[ov]"
        ov_y = "0"
    elif mode == "climax_pop":
        ov_filter = (
            f"[1:v]format=rgba,"
            f"fade=t=in:st=0:d=0.14:alpha=1,"
            f"fade=t=out:st={out_start:.4f}:d=0.13:alpha=1[ov]"
        )
        ov_y = "if(lt(t,0.16),16*(1-t/0.16)*(1-t/0.16),0)"
    else:  # slide_up (200-230ms snappy motion)
        ov_filter = (
            f"[1:v]format=rgba,"
            f"fade=t=in:st=0:d=0.20:alpha=1,"
            f"fade=t=out:st={out_start:.4f}:d=0.13:alpha=1[ov]"
        )
        ov_y = "if(lt(t,0.23),14*(1-t/0.23)*(1-t/0.23),0)"

    filter_complex = (
        f"{vbase_flt};"
        f"{ov_filter};"
        f"[vbase][ov]overlay=x=0:y='{ov_y}':eval=frame:shortest=1:format=auto{ass_flt},format=yuv420p[vout]"
    )
    run_ffmpeg(
        [
            "-i",
            str(src_media),
            "-loop",
            "1",
            "-t",
            f"{clip_dur_exact:.4f}",
            "-i",
            str(ov_path),
            "-filter_complex",
            filter_complex,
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


def render_manifest(manifest_path: Path, root_dir: Path) -> None:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    fps = int(manifest.get("fps", 30))
    xfade_dur = float(manifest.get("xfade_duration", 0.20))
    gap_between = float(manifest.get("gap_between", 0.14))
    tail_pad = float(manifest.get("tail_pad", 0.30))
    bgm_volume = float(manifest.get("bgm_volume", 0.14))

    final_mp4 = resolve_path(root_dir, manifest["output_mp4"])
    final_srt = resolve_path(root_dir, manifest["output_srt"])
    final_mp4.parent.mkdir(parents=True, exist_ok=True)
    final_srt.parent.mkdir(parents=True, exist_ok=True)

    scenes: list[dict[str, Any]] = manifest["scenes"]
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_ep02_v2_render_"))

    try:
        vo_wavs: list[Path] = []
        raw_durs: list[float] = []
        for idx, sc in enumerate(scenes, start=1):
            wav_path = resolve_path(root_dir, sc["audio_file"])
            if not wav_path.exists():
                raise FileNotFoundError(f"Missing scene audio: {wav_path}")
            dur = get_duration(wav_path)
            vo_wavs.append(wav_path)
            raw_durs.append(dur)
            print(f"Scene {idx} ({sc['id']}) VO: {dur:.2f}s")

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

        gap_wav = tmp_dir / "gap.wav"
        tail_wav = tmp_dir / "tail.wav"
        run_ffmpeg(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{gap_between:.3f}", str(gap_wav)])
        run_ffmpeg(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{tail_pad:.3f}", str(tail_wav)])

        concat_list = tmp_dir / "vo_concat.txt"
        concat_lines = []
        for idx, w in enumerate(vo_wavs):
            concat_lines.append(f"file '{w.as_posix()}'")
            concat_lines.append(f"file '{(gap_wav if idx < len(vo_wavs) - 1 else tail_wav).as_posix()}'")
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
            generate_lofi_bgm(bgm_wav, total_audio_dur)

        # Collect Micro-SFX cues
        sfx_cues: list[tuple[Path, int, float]] = []
        for idx, sc in enumerate(scenes):
            for sfx in sc.get("sfx", []):
                sfx_path = resolve_path(root_dir, sfx["file"])
                if not sfx_path.exists():
                    raise FileNotFoundError(f"Missing SFX: {sfx_path}")
                delay_ms = max(0, int(round((starts[idx] + float(sfx.get("offset", 0.0))) * 1000)))
                sfx_cues.append((sfx_path, delay_ms, float(sfx.get("volume", 0.16))))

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
            f"alimiter=limit=0.89:attack=5:release=50[out]"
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

        # Render per-scene video clips
        scene_mp4s: list[Path] = []
        clip_durs: list[float] = []
        for idx, sc in enumerate(scenes, start=1):
            clip_dur = scene_slots[idx - 1] + (xfade_dur if idx < len(scenes) else 0.0)
            n_frames = max(1, int(round(clip_dur * fps)))
            clip_dur_exact = n_frames / fps
            clip_durs.append(clip_dur_exact)
            out_clip = tmp_dir / f"scene_{idx:02d}.mp4"
            src_dur, mode_tag = render_scene_clip(sc, root_dir, clip_dur_exact, fps, out_clip, tmp_dir)
            scene_mp4s.append(out_clip)
            print(f"Rendered Scene {idx} ({sc['id']}): {src_dur:.2f}s -> {clip_dur_exact:.2f}s ({mode_tag})")

        # Concatenate via xfade + mux audio
        inputs: list[str] = []
        for mp4 in scene_mp4s:
            inputs.extend(["-i", str(mp4)])
        inputs.extend(["-i", str(mixed_audio)])

        filter_parts: list[str] = []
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

        # Synced SRT & combined ASS (phrase-level when `ass_subs` or `overlays` carry `text`)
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
                    txt = cue.get("text") or sc["caption"]
                    srt_lines.append(
                        f"{cue_idx}\n{format_srt_time(base_st + rel_st)} --> {format_srt_time(base_st + rel_en)}\n{txt}\n"
                    )
                    combined_ass_cues.append(
                        {
                            "start": base_st + rel_st,
                            "end": base_st + rel_en,
                            "anim": cue.get("anim", "pop"),
                            "ass_text": cue.get("ass_text", ""),
                            "chunks": cue.get("chunks"),
                        }
                    )
                    cue_idx += 1
            elif overlays and any(ov.get("text") for ov in overlays):
                for ov in overlays:
                    rel_st = float(ov.get("start", 0.0))
                    rel_en = float(ov["end"]) if ov.get("end") is not None else vo_dur
                    rel_en = min(vo_dur, rel_en)
                    if rel_en <= rel_st:
                        rel_en = min(vo_dur, rel_st + 0.5)
                    txt = ov.get("text") or sc["caption"]
                    srt_lines.append(
                        f"{cue_idx}\n{format_srt_time(base_st + rel_st)} --> {format_srt_time(base_st + rel_en)}\n{txt}\n"
                    )
                    cue_idx += 1
            else:
                srt_lines.append(
                    f"{cue_idx}\n{format_srt_time(base_st)} --> {format_srt_time(base_st + vo_dur)}\n{sc['caption']}\n"
                )
                cue_idx += 1
        final_srt.write_text("\n".join(srt_lines), encoding="utf-8")
        if combined_ass_cues:
            final_ass = final_srt.with_suffix(".ass")
            write_ass_file(final_ass, combined_ass_cues)
            print(f"ASS: {final_ass}")

        # Technical Summary
        check = subprocess.run(
            [FFMPEG, "-i", str(final_mp4), "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        print("\n=== EP 02 V2 LOCAL RENDER SUMMARY ===")
        print(f"MP4: {final_mp4} ({final_mp4.stat().st_size:,} bytes)")
        print(f"SRT: {final_srt}")
        for line in check.stderr.splitlines():
            if any(k in line for k in ("Duration:", "Stream #0:", "mean_volume", "max_volume")):
                print(" ", line.strip())
        print("Scene Timings:")
        for idx, slot in enumerate(scene_slots, start=1):
            print(f"  S{idx:02d}: start={starts[idx - 1]:.2f}s, slot={slot:.2f}s, vo={raw_durs[idx - 1]:.2f}s")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render EP 02 V2 locally with FFmpeg.")
    parser.add_argument(
        "--manifest",
        default="canva/Gundam Assemble/EP02/ep02-v2-manifest.json",
        help="Path to V2 manifest JSON.",
    )
    parser.add_argument("--root", default=".", help="Workspace root.")
    args = parser.parse_args()
    render_manifest(Path(args.manifest).resolve(), Path(args.root).resolve())


if __name__ == "__main__":
    main()
