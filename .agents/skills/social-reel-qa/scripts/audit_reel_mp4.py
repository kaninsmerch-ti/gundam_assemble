"""
Automated MP4 Technical & Visual Contact-Sheet Auditor for `social-reel-qa`.
Verifies 1080x1920, 30 fps, stereo audio, loudness/clipping bounds, duration,
and extracts an 8-frame 4x2 QA contact sheet (starting at Frame 0 / 0.0s)
using imageio-ffmpeg.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

import imageio_ffmpeg


def run_ffmpeg(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def parse_hms_duration(stderr: str) -> float | None:
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", stderr)
    if not m:
        return None
    h, mn, sec = int(m.group(1)), int(m.group(2)), float(m.group(3))
    return h * 3600 + mn * 60 + sec


def parse_video_stream(stderr: str) -> dict[str, object]:
    m = re.search(
        r"Stream #\d+:\d+.*?Video:\s*([^,]+).*?,\s*(\d+)x(\d+).*?,\s*(\d+(?:\.\d+)?)\s*fps",
        stderr,
    )
    if not m:
        return {"found": False}
    return {
        "found": True,
        "codec": m.group(1).strip(),
        "width": int(m.group(2)),
        "height": int(m.group(3)),
        "fps": float(m.group(4)),
    }


def parse_audio_stream(stderr: str) -> dict[str, object]:
    m = re.search(
        r"Stream #\d+:\d+.*?Audio:\s*([^,]+),\s*(\d+)\s*Hz,\s*(mono|stereo|\d+\s*channels)",
        stderr,
    )
    if not m:
        return {"found": False}
    return {
        "found": True,
        "codec": m.group(1).strip(),
        "sample_rate_hz": int(m.group(2)),
        "channels": m.group(3).strip(),
    }


def parse_volumedetect(stderr: str) -> tuple[float | None, float | None]:
    mean_m = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", stderr)
    max_m = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", stderr)
    return (
        float(mean_m.group(1)) if mean_m else None,
        float(max_m.group(1)) if max_m else None,
    )


def build_contact_sheet(
    ffmpeg: str,
    mp4_path: Path,
    duration: float,
    sheet_path: Path,
) -> list[float]:
    timestamps = [0.0]
    safe_end = max(0.5, duration - 0.5)
    for i in range(1, 8):
        timestamps.append(round((safe_end * i) / 7.5, 2))

    sheet_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmpdir:
        frame_files: list[Path] = []
        for idx, ts in enumerate(timestamps):
            out_frame = Path(tmpdir) / f"f_{idx:02d}.jpg"
            proc = run_ffmpeg(
                [
                    ffmpeg,
                    "-y",
                    "-ss",
                    f"{ts:.2f}",
                    "-i",
                    str(mp4_path),
                    "-frames:v",
                    "1",
                    "-vf",
                    "scale=270:480",
                    "-q:v",
                    "2",
                    str(out_frame),
                ]
            )
            if proc.returncode != 0 or not out_frame.exists():
                raise RuntimeError(f"Failed to extract QA frame at {ts}s: {proc.stderr[-300:]}")
            frame_files.append(out_frame)

        inputs: list[str] = []
        for f in frame_files:
            inputs.extend(["-i", str(f)])

        filter_complex = (
            "[0:v][1:v][2:v][3:v]hstack=inputs=4[top];"
            "[4:v][5:v][6:v][7:v]hstack=inputs=4[bot];"
            "[top][bot]vstack=inputs=2[out]"
        )
        tile_proc = run_ffmpeg(
            [
                ffmpeg,
                "-y",
                *inputs,
                "-filter_complex",
                filter_complex,
                "-map",
                "[out]",
                "-q:v",
                "2",
                str(sheet_path),
            ]
        )
        if tile_proc.returncode != 0 or not sheet_path.exists():
            raise RuntimeError(f"Failed to assemble QA contact sheet: {tile_proc.stderr[-300:]}")
    return timestamps


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit exported 9:16 Reel MP4 for Social Reel QA.")
    parser.add_argument("--input", required=True, help="Path to exported .mp4 video")
    parser.add_argument("--sheet", default="", help="Output path for 4x2 QA contact sheet (.jpg)")
    parser.add_argument("--min-duration", type=float, default=20.0)
    parser.add_argument("--max-duration", type=float, default=90.0)
    args = parser.parse_args()

    mp4_path = Path(args.input).resolve()
    sheet_path = (
        Path(args.sheet).resolve()
        if args.sheet
        else mp4_path.with_name(f"{mp4_path.stem}_qa_sheet.jpg")
    )

    findings: list[dict[str, str]] = []

    if not mp4_path.exists() or os.path.getsize(mp4_path) == 0:
        findings.append(
            {
                "severity": "BLOCKER",
                "pillar": "Technical Delivery Spec",
                "message": f"MP4 file missing or empty: {mp4_path}",
            }
        )
        print(json.dumps({"ok": False, "findings": findings}, indent=2, ensure_ascii=False))
        return 1

    size_bytes = os.path.getsize(mp4_path)
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    probe = run_ffmpeg([ffmpeg, "-i", str(mp4_path), "-f", "null", "-"])
    duration = parse_hms_duration(probe.stderr) or 0.0
    video = parse_video_stream(probe.stderr)
    audio = parse_audio_stream(probe.stderr)

    vol = run_ffmpeg([ffmpeg, "-i", str(mp4_path), "-af", "volumedetect", "-vn", "-f", "null", "-"])
    mean_db, max_db = parse_volumedetect(vol.stderr)

    if not video.get("found"):
        findings.append(
            {"severity": "BLOCKER", "pillar": "Technical Delivery Spec", "message": "No video stream found."}
        )
    else:
        w, h, fps = video["width"], video["height"], float(video["fps"])  # type: ignore[index]
        if (w, h) != (1080, 1920):
            findings.append(
                {
                    "severity": "BLOCKER",
                    "pillar": "Technical Delivery Spec",
                    "message": f"Expected 1080x1920 resolution, found {w}x{h}.",
                }
            )
        if abs(fps - 30.0) > 0.2:
            findings.append(
                {
                    "severity": "BLOCKER",
                    "pillar": "Technical Delivery Spec",
                    "message": f"Expected 30 fps, found {fps} fps.",
                }
            )

    if duration <= 0:
        findings.append(
            {"severity": "BLOCKER", "pillar": "Hook & Retention", "message": "Video duration is <= 0s."}
        )
    elif duration < args.min_duration or duration > args.max_duration:
        findings.append(
            {
                "severity": "MAJOR",
                "pillar": "Hook & Retention",
                "message": f"Duration {duration:.2f}s outside target [{args.min_duration}s, {args.max_duration}s].",
            }
        )

    if not audio.get("found"):
        findings.append(
            {"severity": "BLOCKER", "pillar": "Motion & Audio Mix", "message": "No audio stream found."}
        )
    else:
        if audio.get("channels") != "stereo":
            findings.append(
                {
                    "severity": "BLOCKER",
                    "pillar": "Technical Delivery Spec",
                    "message": f"Expected stereo audio, found {audio.get('channels')}.",
                }
            )
        if max_db is not None and max_db >= -0.3:
            findings.append(
                {
                    "severity": "BLOCKER",
                    "pillar": "Motion & Audio Mix",
                    "message": f"Audio clipping detected: max_volume={max_db:.1f} dB (>= -0.3 dB).",
                }
            )
        if mean_db is None or mean_db < -28.0:
            findings.append(
                {
                    "severity": "BLOCKER",
                    "pillar": "Motion & Audio Mix",
                    "message": f"Audio near-silent or unreadable: mean_volume={mean_db} dB.",
                }
            )
        elif mean_db < -20.0 or mean_db > -10.0:
            findings.append(
                {
                    "severity": "MAJOR",
                    "pillar": "Motion & Audio Mix",
                    "message": f"Mean audio loudness {mean_db:.1f} dB outside [-20, -10] dB target.",
                }
            )

    sheet_timestamps = build_contact_sheet(ffmpeg, mp4_path, duration, sheet_path)
    blockers = [f for f in findings if f["severity"] == "BLOCKER"]

    summary = {
        "ok": len(blockers) == 0,
        "file": str(mp4_path),
        "size_bytes": size_bytes,
        "duration_s": round(duration, 2),
        "video": video,
        "audio": {**audio, "mean_volume_db": mean_db, "max_volume_db": max_db},
        "contact_sheet": str(sheet_path),
        "contact_sheet_timestamps_s": sheet_timestamps,
        "blocker_count": len(blockers),
        "findings": findings,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0 if len(blockers) == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
