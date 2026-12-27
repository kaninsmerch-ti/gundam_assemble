"""
Copy verified local assets into `remotion-studio/public/`, build the frame-exact
synced audio mix (`pilot-v3-audio.wav`, 0 extra TTS credits!), and emit
`remotion-studio/src/pilotTimings.json` matching the 30 fps Remotion timeline.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import imageio_ffmpeg

ROOT_DIR = Path(__file__).resolve().parents[1]
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
FPS = 30
BEAT_PAD = 0.08
TRANS_FRAMES = 12  # 0.40s smooth spring transition overlap

FONTS_DIR = ROOT_DIR / "assets" / "fonts"
CUTOUT_DIR = ROOT_DIR / "assets" / "miniature-references" / "cutouts"
TIMINGS_PATH = ROOT_DIR / "assets" / "audio" / "pilot_unicorn_paxa_scenes" / "vo_timings.json"
BGM_PATH = ROOT_DIR / "assets" / "audio" / "ep02_scenes" / "invideo_ready" / "ep02_lofi_bgm.wav"
SFX_IMPACT = ROOT_DIR / "assets" / "audio" / "ep02_v2_scenes" / "invideo_ready" / "sfx_impact.wav"
SFX_WHOOSH = ROOT_DIR / "assets" / "audio" / "ep02_v2_scenes" / "invideo_ready" / "sfx_whoosh.wav"
SFX_POP = ROOT_DIR / "assets" / "audio" / "ep02_v2_scenes" / "invideo_ready" / "sfx_pop.wav"

PUB_DIR = ROOT_DIR / "remotion-studio" / "public"
SRC_DIR = ROOT_DIR / "remotion-studio" / "src"


def run_ffmpeg(args: list[str]) -> None:
    res = subprocess.run([FFMPEG, "-y", "-hide_banner", "-loglevel", "error", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{res.stderr}")


def pick_pause(pauses: list[dict], frac: float, dur: float, mn: float, mx: float) -> float:
    target = dur * frac
    cands = [float(p["end"]) for p in pauses if mn <= float(p["end"]) <= mx]
    if cands:
        return min(cands, key=lambda x: abs(x - target))
    return max(mn, min(mx, target))


def main() -> int:
    (PUB_DIR / "fonts").mkdir(parents=True, exist_ok=True)
    (PUB_DIR / "images").mkdir(parents=True, exist_ok=True)
    (PUB_DIR / "audio").mkdir(parents=True, exist_ok=True)
    SRC_DIR.mkdir(parents=True, exist_ok=True)

    # 1) Copy fonts
    for f in ("Kanit-ExtraBold.ttf", "Kanit-Bold.ttf", "Prompt-SemiBold.ttf"):
        shutil.copy2(FONTS_DIR / f, PUB_DIR / "fonts" / f)

    # 2) Copy verified official cutouts & box cover
    img_map = {
        "EX01-U01-unicorn-color.png": "unicorn-color.png",
        "EX01-U02-torohachi-cutout.png": "torohachi.png",
        "EX01-U03-delta-plus-cutout.png": "delta-plus.png",
        "ST01-U04-chars-zaku-ii-cutout.png": "chars-zaku.png",
        "EX01-box-cover-cropped.png": "ex01-box-cover.png",
    }
    for src_name, dst_name in img_map.items():
        shutil.copy2(CUTOUT_DIR / src_name, PUB_DIR / "images" / dst_name)
    print(f"Copied {len(img_map)} verified images + 3 Thai fonts into remotion-studio/public/")

    # 3) Compute exact frame-locked beat schedule
    vo = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    beat_ids = ["B01", "B02", "B03", "B04", "B05", "B06"]
    beat_dur_frames = [max(45, round((float(vo[b]["duration"]) + BEAT_PAD) * FPS)) for b in beat_ids]
    beat_start_frames: list[int] = []
    acc = 0
    for df in beat_dur_frames:
        beat_start_frames.append(acc)
        acc += df
    total_frames = acc
    total_dur = total_frames / FPS

    # Mid-beat cues in scene-local seconds -> frames
    b03_sec = pick_pause(vo["B03"].get("pauses", []), 0.56, beat_dur_frames[2] / FPS, 1.20, beat_dur_frames[2] / FPS - 0.60)
    b04_sec = pick_pause(vo["B04"].get("pauses", []), 0.42, beat_dur_frames[3] / FPS, 0.90, beat_dur_frames[3] / FPS - 0.80)
    b05_p1_sec = 0.45
    b05_p2_sec = pick_pause(vo["B05"].get("pauses", []), 0.52, beat_dur_frames[4] / FPS, 1.25, beat_dur_frames[4] / FPS - 0.55)
    b06_swap_sec = pick_pause(vo["B06"].get("pauses", []), 0.60, beat_dur_frames[5] / FPS, 2.00, beat_dur_frames[5] / FPS - 0.95)

    cues_sec = {
        "b03_badge": round(b03_sec, 3),
        "b04_spec": round(b04_sec, 3),
        "b05_p1": round(b05_p1_sec, 3),
        "b05_p2": round(b05_p2_sec, 3),
        "b06_swap": round(b06_swap_sec, 3),
    }
    cue_frames = {k: round(v * FPS) for k, v in cues_sec.items()}

    timings_out = {
        "fps": FPS,
        "transFrames": TRANS_FRAMES,
        "totalFrames": total_frames,
        "totalDurationS": round(total_dur, 3),
        "beatIds": beat_ids,
        "beatStartFrames": beat_start_frames,
        "beatDurFrames": beat_dur_frames,
        "cueFrames": cue_frames,
    }
    (SRC_DIR / "pilotTimings.json").write_text(json.dumps(timings_out, indent=2), encoding="utf-8")
    print(f"Saved remotion-studio/src/pilotTimings.json | {total_frames} frames ({total_dur:.2f}s)")

    # 4) Build exact synced stereo 48kHz audio mix (VO + BGM + Micro-SFX)
    inputs: list[str] = []
    fc: list[str] = []
    for i, bid in enumerate(beat_ids):
        wav = Path(vo[bid]["wav"])
        inputs.extend(["-i", str(wav)])
        delay_ms = int(round((beat_start_frames[i] / FPS) * 1000))
        fc.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={delay_ms}|{delay_ms}[vo{i}]")

    bgm_idx = len(beat_ids)
    inputs.extend(["-stream_loop", "-1", "-i", str(BGM_PATH)])
    fade_st = max(0.5, total_dur - 0.55)
    fc.append(
        f"[{bgm_idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
        f"atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS,"
        f"volume=0.09,afade=t=in:st=0:d=0.22,afade=t=out:st={fade_st:.3f}:d=0.55[bgm]"
    )

    s = [f / FPS for f in beat_start_frames]
    sfx_events = [
        (SFX_IMPACT, 0.00, 0.20),
        (SFX_WHOOSH, max(0.0, s[1] - 0.18), 0.21),
        (SFX_WHOOSH, max(0.0, s[2] - 0.18), 0.22),
        (SFX_IMPACT, s[2] + cues_sec["b03_badge"], 0.26),  # NT-D lockdown slam!
        (SFX_WHOOSH, max(0.0, s[3] - 0.18), 0.22),
        (SFX_POP, s[3] + 0.28, 0.14),
        (SFX_POP, s[3] + cues_sec["b04_spec"], 0.17),
        (SFX_WHOOSH, max(0.0, s[4] - 0.18), 0.21),
        (SFX_POP, s[4] + cues_sec["b05_p1"], 0.15),
        (SFX_POP, s[4] + cues_sec["b05_p2"], 0.15),
        (SFX_WHOOSH, max(0.0, s[5] - 0.18), 0.22),
        (SFX_IMPACT, s[5], 0.26),
        (SFX_POP, s[5] + cues_sec["b06_swap"], 0.17),
    ]

    mix_labels = [f"[vo{i}]" for i in range(len(beat_ids))] + ["[bgm]"]
    next_idx = bgm_idx + 1
    for i, (spath, st, vol) in enumerate(sfx_events):
        inputs.extend(["-i", str(spath)])
        dms = max(0, int(round(st * 1000)))
        lbl = f"[sfx{i}]"
        fc.append(f"[{next_idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={vol:.3f},adelay={dms}|{dms}{lbl}")
        mix_labels.append(lbl)
        next_idx += 1

    n_mix = len(mix_labels)
    fc.append(
        f"{''.join(mix_labels)}amix=inputs={n_mix}:normalize=0:duration=longest,"
        f"atrim=0:{total_dur:.3f},alimiter=limit=0.89:attack=3:release=50[aout]"
    )

    out_wav = PUB_DIR / "audio" / "pilot-v3-audio.wav"
    run_ffmpeg([
        *inputs, "-filter_complex", ";".join(fc), "-map", "[aout]",
        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out_wav),
    ])
    print(f"Built audio mix: {out_wav.relative_to(ROOT_DIR)} ({out_wav.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
