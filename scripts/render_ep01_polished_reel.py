"""
Gundam Assemble — EP 1 (Option A) Studio Polish Renderer
========================================================
Combines the 6 Canva 1080x1920 PNG scenes with beat-synced Thai voiceover clips,
smooth Ken Burns zoom motion, snappy xfade transitions, subtle royalty-free
warm lo-fi ambient underscore (-22 dB), and crisp voice loudness normalization.

Output:
  canva/Gundam Assemble/EP01/EP01-Gundam-Assemble-POLISHED-FINAL.mp4
  canva/Gundam Assemble/EP01/EP01-Gundam-Assemble-POLISHED-FINAL.srt
"""

from __future__ import annotations

import math
import re
import struct
import subprocess
import tempfile
import wave
from pathlib import Path

import imageio_ffmpeg

ROOT = Path(__file__).resolve().parent.parent
CANVA_EP01_DIR = ROOT / "canva" / "Gundam Assemble" / "EP01"
AUDIO_SCENES_DIR = ROOT / "assets" / "audio" / "ep01_scenes"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

FPS = 30
XFADE_DUR = 0.22  # crisp 0.22s CapCut-style transition
GAP_BETWEEN = 0.16  # natural conversational pause between scenes
TAIL_PAD = 0.25  # clean hard-cut tail after final syllable

SCENE_SPECS = [
    (
        "EP01-scene-01-hook.png",
        "ep01-s01.mp3",
        "zoom_in_slow",
        "สายต่อกันพลาเคยเป็นปะ… ต่อเสร็จสวยๆ สุดท้ายก็ตั้งตู้ฝุ่นเกาะ ไม่ได้จับอีกเลย",
    ),
    (
        "EP01-scene-02-reveal.png",
        "ep01-s02.mp3",
        "zoom_out_slow",
        "จนผมไปลองจัดกล่องนี้มา… Gundam Assemble บอร์ดเกมกันพลาจิ๋ว 5 ซม. จาก Bandai",
    ),
    (
        "EP01-scene-03-honest-flaws.png",
        "ep01-s03.mp3",
        "zoom_in_gentle",
        "เอาจริงตอนแรกก็แอบลังเลนะ หุ่นมันจิ๋วแค่ 5 ซม. ฉากในกล่องก็เป็นกระดาษ แถมเปิดมาเป็นพลาสติกสีเทา ต้องมาตัดเส้นหรือทำสีเอง",
    ),
    (
        "EP01-scene-04-the-turn.png",
        "ep01-s04.mp3",
        "zoom_in_punch",
        "แต่พอได้ลองตั้งกระดานเล่นกับเพื่อนจริงๆ เออ… มันส์กว่าที่คิดเยอะ!",
    ),
    (
        "EP01-scene-05-value-rules.png",
        "ep01-s05.mp3",
        "zoom_out_slow",
        "ฟีลเหมือนเอา Warhammer มาย่อส่วนเป็นกันดั้ม แต่เล่นง่ายกว่ามาก ไม่ต้องวัดตลับเมตร เดินตามช่องหกเหลี่ยม แล้วทอยเต๋า D10 สู้กันเลย แถมงบแค่พันต้นๆ กล่องเดียวได้หุ่น 6 ตัว เล่นได้ 2 คนครบ",
    ),
    (
        "EP01-scene-06-soft-cta.png",
        "ep01-s06.mp3",
        "zoom_in_calm",
        "ใครสายต่อหุ่นแต่อยากลองเอาหุ่นมาสู้กันจริงๆ ผมว่าอันนี้เริ่มง่ายสุดละ เล่นยากไหม หรือไม่ทำสีเล่นได้หรือเปล่า เมนต์ถามไว้เลย เดี๋ยวทำคลิปตอบให้ครับ",
    ),
]

TRANSITIONS = ["smoothleft", "fade", "smoothleft", "fade", "fade"]


def run_ffmpeg(args: list[str]) -> str:
    cmd = [FFMPEG, "-y", *args]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\nCMD: {' '.join(cmd)}\nSTDERR:\n{res.stderr}")
    return res.stderr


def get_duration(media_path: Path) -> float:
    res = subprocess.run([FFMPEG, "-i", str(media_path)], capture_output=True, text=True)
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", res.stderr)
    if not m:
        raise RuntimeError(f"Could not parse duration for {media_path}:\n{res.stderr}")
    h, mi, s = int(m.group(1)), int(m.group(2)), float(m.group(3))
    return h * 3600 + mi * 60 + s


def generate_lofi_bgm_and_whooshes(
    out_wav: Path,
    total_duration: float,
    transition_times: list[float],
    sample_rate: int = 44100,
) -> None:
    """Synthesize a warm, mellow, royalty-free lo-fi electric piano chord pad + subtle air whooshes."""
    n_samples = int(math.ceil(total_duration * sample_rate))
    # Warm lo-fi Rhodes progression: Fmaj7 -> Em7 -> Dm7 -> Cmaj7 (each 4.0 seconds)
    chords = [
        [174.61, 220.00, 261.63, 329.63],  # Fmaj7
        [164.81, 196.00, 246.94, 293.66],  # Em7
        [146.83, 174.61, 220.00, 261.63],  # Dm7
        [130.81, 164.81, 196.00, 246.94],  # Cmaj7
    ]
    chord_len = 4.0
    two_pi = 2.0 * math.pi

    # Deterministic soft noise generator for subtle transition air whoosh
    seed = 1337
    frames = bytearray()
    lp = 0.0

    for i in range(n_samples):
        t = i / sample_rate
        # Chord envelope
        c_idx = int(t / chord_len) % len(chords)
        ct = t % chord_len
        # Smooth attack (0.35s) and gentle sustain/release
        env = 1.0
        if ct < 0.35:
            env = ct / 0.35
        elif ct > chord_len - 0.35:
            env = (chord_len - ct) / 0.35
        # Soft tremolo
        trem = 0.88 + 0.12 * math.sin(two_pi * 1.8 * t)

        val = 0.0
        for f in chords[c_idx]:
            # Warm fundamental + subtle 2nd harmonic (Rhodes bell warmth)
            val += 0.65 * math.sin(two_pi * f * t) + 0.14 * math.sin(two_pi * 2.0 * f * t)
        val = (val / len(chords[c_idx])) * env * trem * 0.22

        # Soft bass pulse on every 2s beat
        bass_f = chords[c_idx][0] * 0.5
        bt = t % 2.0
        b_env = math.exp(-bt * 2.4) * min(1.0, bt / 0.03)
        val += 0.16 * math.sin(two_pi * bass_f * t) * b_env

        # Subtle air whoosh at scene transitions
        seed = (seed * 1664525 + 1013904223) & 0xFFFFFFFF
        white = ((seed / 0xFFFFFFFF) * 2.0) - 1.0
        # Simple 1-pole lowpass for warm soft air
        lp = lp + 0.07 * (white - lp)
        whoosh = 0.0
        for tt in transition_times:
            dt = t - tt
            if -0.18 <= dt <= 0.18:
                w_env = math.cos((dt / 0.18) * (math.pi / 2.0)) ** 2
                whoosh += lp * w_env * 0.28
        val += whoosh

        # Overall fade-in (0.4s) & fade-out (0.8s)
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


def build_zoompan_filter(motion: str, n_frames: int) -> str:
    # Upscale slightly before zoompan so sub-pixel motion is silky smooth with zero jitter
    if motion == "zoom_in_slow":
        z_expr = f"1.0+0.06*(on/{n_frames})"
    elif motion == "zoom_out_slow":
        z_expr = f"1.06-0.06*(on/{n_frames})"
    elif motion == "zoom_in_gentle":
        z_expr = f"1.0+0.05*(on/{n_frames})"
    elif motion == "zoom_in_punch":
        z_expr = f"1.0+0.08*(on/{n_frames})"
    else:  # zoom_in_calm
        z_expr = f"1.0+0.045*(on/{n_frames})"

    return (
        f"scale=2160:3840:flags=lanczos,"
        f"zoompan=z='{z_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
        f"d={n_frames}:s=1080x1920:fps={FPS},"
        f"setsar=1,format=yuv420p"
    )


def main() -> None:
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_ep01_polish_"))
    try:
        trimmed_wavs: list[Path] = []
        raw_durs: list[float] = []

        # 1. Trim silence cleanly from each scene clip and convert to 44.1kHz stereo WAV
        for idx, (_, mp3_name, _, _) in enumerate(SCENE_SPECS, start=1):
            src_mp3 = AUDIO_SCENES_DIR / mp3_name
            if not src_mp3.exists():
                raise FileNotFoundError(f"Missing scene audio: {src_mp3}")
            wav_out = tmp_dir / f"s{idx:02d}_trim.wav"
            run_ffmpeg(
                [
                    "-i",
                    str(src_mp3),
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
            print(f"Scene {idx} trimmed audio: {dur:.2f}s")

        # 2. Compute exact scene clip durations & start offsets
        # Each scene plays its spoken line + GAP_BETWEEN (except last gets TAIL_PAD).
        # Because xfade overlaps adjacent scenes by XFADE_DUR, we pad video clip duration by XFADE_DUR
        # so total video duration == total audio duration!
        scene_spoken_slots: list[float] = []
        for idx, d in enumerate(raw_durs):
            pad = TAIL_PAD if idx == len(raw_durs) - 1 else GAP_BETWEEN
            scene_spoken_slots.append(d + pad)

        total_audio_dur = sum(scene_spoken_slots)
        print(f"Total synced duration: {total_audio_dur:.2f}s")

        # Calculate exact start times for SRT & transition whooshes
        starts: list[float] = []
        cur = 0.0
        for slot in scene_spoken_slots:
            starts.append(cur)
            cur += slot
        transition_times = starts[1:]

        # Build padded audio track by concatenating trimmed wavs + exact silence gaps
        gap_wav = tmp_dir / "gap.wav"
        tail_wav = tmp_dir / "tail.wav"
        run_ffmpeg(["-f", "lavfi", "-i", f"anullsrc=r=44100:cl=stereo", "-t", f"{GAP_BETWEEN:.3f}", str(gap_wav)])
        run_ffmpeg(["-f", "lavfi", "-i", f"anullsrc=r=44100:cl=stereo", "-t", f"{TAIL_PAD:.3f}", str(tail_wav)])

        concat_list = tmp_dir / "audio_concat.txt"
        lines = []
        for idx, w in enumerate(trimmed_wavs):
            lines.append(f"file '{w.as_posix()}'")
            if idx < len(trimmed_wavs) - 1:
                lines.append(f"file '{gap_wav.as_posix()}'")
            else:
                lines.append(f"file '{tail_wav.as_posix()}'")
        concat_list.write_text("\n".join(lines), encoding="utf-8")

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
                "highpass=f=75,acompressor=threshold=-16dB:ratio=2.5:attack=10:release=80,loudnorm=I=-15:TP=-1.5:LRA=9",
                "-ar",
                "44100",
                "-ac",
                "2",
                str(vo_master),
            ]
        )

        # 3. Synthesize subtle warm lo-fi underscore + soft transition whooshes (-21 dB under VO)
        bgm_wav = tmp_dir / "bgm_lofi.wav"
        generate_lofi_bgm_and_whooshes(bgm_wav, total_audio_dur, transition_times)

        mixed_audio = tmp_dir / "mixed_audio.m4a"
        run_ffmpeg(
            [
                "-i",
                str(vo_master),
                "-i",
                str(bgm_wav),
                "-filter_complex",
                "[0:a]volume=1.0[vo];[1:a]volume=0.22[bg];[vo][bg]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[out]",
                "-map",
                "[out]",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                str(mixed_audio),
            ]
        )

        # 4. Render each of the 6 Canva PNGs with silky Ken Burns motion
        scene_mp4s: list[Path] = []
        clip_durs: list[float] = []
        for idx, (png_name, _, motion, _) in enumerate(SCENE_SPECS, start=1):
            src_png = CANVA_EP01_DIR / png_name
            if not src_png.exists():
                raise FileNotFoundError(f"Missing Canva scene PNG: {src_png}")
            # Add XFADE_DUR to every scene except the last (actually add to scenes 0..4 so overlap works seamlessly)
            clip_dur = scene_spoken_slots[idx - 1] + (XFADE_DUR if idx < len(SCENE_SPECS) else 0.0)
            n_frames = max(1, int(round(clip_dur * FPS)))
            clip_dur_exact = n_frames / FPS
            clip_durs.append(clip_dur_exact)

            out_clip = tmp_dir / f"scene_{idx:02d}.mp4"
            vf = build_zoompan_filter(motion, n_frames)
            run_ffmpeg(
                [
                    "-loop",
                    "1",
                    "-i",
                    str(src_png),
                    "-vf",
                    vf,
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
            scene_mp4s.append(out_clip)
            print(f"Rendered Scene {idx} Ken Burns clip: {clip_dur_exact:.2f}s ({motion})")

        # 5. Chain crisp xfade transitions across all 6 clips and mux mixed audio!
        inputs = []
        for mp4 in scene_mp4s:
            inputs.extend(["-i", str(mp4)])
        inputs.extend(["-i", str(mixed_audio)])

        filter_parts = []
        prev_label = "[0:v]"
        offset = clip_durs[0] - XFADE_DUR
        for i in range(1, len(scene_mp4s)):
            out_label = f"[v{i}]" if i < len(scene_mp4s) - 1 else "[vout]"
            trans = TRANSITIONS[i - 1]
            filter_parts.append(
                f"{prev_label}[{i}:v]xfade=transition={trans}:duration={XFADE_DUR:.3f}:offset={offset:.4f}{out_label}"
            )
            prev_label = out_label
            if i < len(scene_mp4s) - 1:
                offset += clip_durs[i] - XFADE_DUR

        final_mp4 = CANVA_EP01_DIR / "EP01-Gundam-Assemble-POLISHED-FINAL.mp4"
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

        # 6. Write beat-synced SRT matching the final video timestamps
        srt_lines = []
        for idx, (_, _, _, caption) in enumerate(SCENE_SPECS, start=1):
            st = starts[idx - 1]
            en = st + raw_durs[idx - 1]
            srt_lines.append(f"{idx}\n{format_srt_time(st)} --> {format_srt_time(en)}\n{caption}\n")
        final_srt = CANVA_EP01_DIR / "EP01-Gundam-Assemble-POLISHED-FINAL.srt"
        final_srt.write_text("\n".join(srt_lines), encoding="utf-8")

        final_dur = get_duration(final_mp4)
        print("\n=== POLISHED EP 1 RENDER COMPLETE ===")
        print(f"MP4: {final_mp4} ({final_mp4.stat().st_size:,} bytes, {final_dur:.2f}s)")
        print(f"SRT: {final_srt}")
        print("Exact Canva/CapCut scene timings:")
        for idx, slot in enumerate(scene_spoken_slots, start=1):
            print(f"  Scene {idx}: {slot:.2f}s (starts at {starts[idx - 1]:.2f}s)")
    finally:
        # Clean up temp dir
        import shutil
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
