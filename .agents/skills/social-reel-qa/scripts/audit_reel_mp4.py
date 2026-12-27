"""
Automated MP4 Technical & Visual Contact-Sheet Auditor for `social-reel-qa`.
Verifies 1080x1920, 30 fps, stereo audio, loudness/clipping bounds, duration,
and extracts an 8-frame 4x2 QA contact sheet (starting at Frame 0 / 0.0s)
using imageio-ffmpeg.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, features as pil_features


STACKED_THAI_RE = re.compile(
    r"[\u0e01-\u0e2e](?:[\u0e31\u0e34-\u0e3a\u0e47][\u0e48-\u0e4c]|[\u0e48-\u0e4c][\u0e31\u0e33\u0e34-\u0e3a\u0e47])"
)
REPO_ROOT = Path(__file__).resolve().parents[4]
ACTIVE_RENDER_SCRIPTS = [
    REPO_ROOT / ".agents" / "skills" / "gundam-assemble-reel-production" / "scripts" / "render_reel.py",
]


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


def find_thai_stacked_clusters(text: str) -> list[str]:
    """Return Thai clusters with 2+ stacked marks (e.g. เบื่อ, กลิ่น, ตั้ง, น้ำ, ซ้ำ)."""
    return STACKED_THAI_RE.findall(text or "")


def collect_manifest_stacked_clusters(manifest_path: Path | None) -> list[str]:
    """Extract stacked Thai clusters across episode manifest titles, Band 1, and captions."""
    if not manifest_path or not manifest_path.exists():
        return []
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception:
        return []
    results: list[str] = []
    title = str(data.get("title") or "").strip()
    if title:
        st = find_thai_stacked_clusters(title)
        if st:
            results.append(f"title: {title} -> {st}")
    for sc in data.get("scenes", []) or []:
        sid = str(sc.get("id") or "scene")
        for field in ("band1_text", "caption", "thai_vo"):
            txt = str(sc.get(field) or "").strip()
            if txt:
                st = find_thai_stacked_clusters(txt)
                if st:
                    results.append(f"{sid}.{field}: {txt} -> {st}")
        for idx, sub in enumerate(sc.get("ass_subs", []) or []):
            st_txt = str(sub.get("text") or sub.get("ass_text") or "").replace("\\N", " ").strip()
            st = find_thai_stacked_clusters(st_txt)
            if st:
                results.append(f"{sid}.ass_subs[{idx}]: {st_txt} -> {st}")
    return results


def _uses_pillow_draw_text(py_path: Path) -> bool:
    try:
        tree = ast.parse(py_path.read_text(encoding="utf-8", errors="ignore"))
    except Exception:
        return False
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr == "text" and isinstance(node.func.value, ast.Name) and node.func.value.id == "draw":
                return True
    return False


def check_thai_shaper_scripts(extra_scripts: list[Path] | None = None) -> dict[str, object]:
    """Fail if active rendering scripts call Pillow draw.text() while libraqm=False."""
    has_raqm = bool(pil_features.check("raqm"))
    issues: list[str] = []
    checked: list[str] = []
    targets = list(ACTIVE_RENDER_SCRIPTS) + list(extra_scripts or [])
    if not has_raqm:
        for py in targets:
            if not py.exists():
                continue
            checked.append(str(py))
            if _uses_pillow_draw_text(py):
                issues.append(
                    f"{py.name} calls Pillow draw.text() while libraqm=False — "
                    "stacked Thai vowels/tone marks will be dropped! Use FFmpeg libass (HarfBuzz) or Edge-headless Chromium."
                )
    return {
        "libraqm": has_raqm,
        "checked_scripts": checked,
        "status": "PASS" if not issues else "FAIL",
        "issues": issues,
    }


def build_textbox_qa_sheet(
    ffmpeg: str,
    mp4_path: Path,
    duration: float,
    out_path: Path,
    num_samples: int = 5,
) -> list[float]:
    """Build a 1:1 native-width (1080px) zoomed QA sheet of Band 1 & Band 3 Thai text boxes."""
    safe_end = max(0.8, duration - 0.8)
    if num_samples <= 1:
        timestamps = [0.5]
    else:
        timestamps = [round(0.5 + (safe_end - 0.5) * i / (num_samples - 1), 2) for i in range(num_samples)]

    out_path.parent.mkdir(parents=True, exist_ok=True)
    strips: list[Image.Image] = []
    with tempfile.TemporaryDirectory(prefix="ga_txtqa_") as tmpdir:
        tmp = Path(tmpdir)
        for idx, ts in enumerate(timestamps):
            frame_png = tmp / f"f_{idx:02d}.png"
            proc = run_ffmpeg(
                [ffmpeg, "-y", "-loglevel", "error", "-ss", f"{ts:.2f}", "-i", str(mp4_path), "-frames:v", "1", str(frame_png)]
            )
            if proc.returncode != 0 or not frame_png.exists():
                continue
            im = Image.open(frame_png).convert("RGB")
            w, h = im.size
            for label, y0, y1 in (("BAND1", 220, 490), ("BAND3", 1060, 1360)):
                crop = im.crop((0, max(0, y0), w, min(h, y1)))
                draw = ImageDraw.Draw(crop)
                tag = f"T={ts:.2f}s {label}"
                draw.rectangle([10, 8, 18 + len(tag) * 7, 30], fill=(20, 20, 26))
                draw.text((14, 12), tag, fill=(245, 184, 65))
                strips.append(crop)

    if not strips:
        return timestamps
    sep_h = 6
    total_h = sum(s.height for s in strips) + sep_h * (len(strips) - 1)
    sheet = Image.new("RGB", (strips[0].width, total_h), (245, 184, 65))
    y = 0
    for s in strips:
        sheet.paste(s, (0, y))
        y += s.height + sep_h
    sheet.save(out_path, format="PNG")
    return timestamps


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit exported 9:16 Reel MP4 for Social Reel QA.")
    parser.add_argument("--input", required=True, help="Path to exported .mp4 video")
    parser.add_argument("--sheet", default="", help="Output path for 4x2 QA contact sheet (.jpg)")
    parser.add_argument("--textbox-sheet", default="", help="Output path for 1:1 Band1/Band3 Thai text-box QA sheet (.png)")
    parser.add_argument("--manifest", default="", help="Optional manifest/storyline JSON to list stacked Thai clusters")
    parser.add_argument("--check-script", action="append", default=[], help="Extra render/overlay Python script to scan for Pillow draw.text()")
    parser.add_argument("--skip-textbox-sheet", action="store_true", help="Skip generating 1:1 textbox QA sheet")
    parser.add_argument("--min-duration", type=float, default=20.0)
    parser.add_argument("--max-duration", type=float, default=90.0)
    args = parser.parse_args()

    mp4_path = Path(args.input).resolve()
    sheet_path = (
        Path(args.sheet).resolve()
        if args.sheet
        else mp4_path.with_name(f"{mp4_path.stem}_qa_sheet.jpg")
    )
    textbox_sheet_path = (
        Path(args.textbox_sheet).resolve()
        if args.textbox_sheet
        else mp4_path.with_name(f"{mp4_path.stem}_textbox_qa.png")
    )
    manifest_path = Path(args.manifest).resolve() if args.manifest else None
    extra_scripts = [Path(p).resolve() for p in args.check_script]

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
    textbox_timestamps: list[float] = []
    if not args.skip_textbox_sheet:
        textbox_timestamps = build_textbox_qa_sheet(ffmpeg, mp4_path, duration, textbox_sheet_path)

    shaper_check = check_thai_shaper_scripts(extra_scripts)
    if shaper_check["status"] == "FAIL":
        for issue in shaper_check["issues"]:  # type: ignore[union-attr]
            findings.append(
                {
                    "severity": "BLOCKER",
                    "pillar": "Thai Typography & 33% Mobile Readability",
                    "message": str(issue),
                }
            )
    stacked_clusters = collect_manifest_stacked_clusters(manifest_path)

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
        "textbox_qa_sheet": None if args.skip_textbox_sheet else str(textbox_sheet_path),
        "textbox_qa_timestamps_s": textbox_timestamps,
        "thai_shaper_check": shaper_check,
        "stacked_thai_clusters": stacked_clusters,
        "blocker_count": len(blockers),
        "findings": findings,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0 if len(blockers) == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
