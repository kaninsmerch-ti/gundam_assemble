"""
Extract halo-free cutouts for EX01-U02 Torohachi, EX01-U03 Delta Plus,
crop EX01 official box cover (remove white letterbox bars), and generate
a dark-navy visual QA sheet (`qa_ex01_trio_dark.png`).
ZERO Pillow `draw.text()` / `ImageDraw` calls.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR / "scripts"))
import extract_miniature_cutouts as emc  # noqa: E402

EX01_DIR = ROOT_DIR / "assets" / "miniature-references" / "EX01"
CUTOUT_DIR = ROOT_DIR / "assets" / "miniature-references" / "cutouts"


def extract_unit(src_path: Path, out_path: Path, remove_interior_holes: bool) -> Image.Image:
    src = Image.open(src_path)
    sw, sh = src.size
    cut = emc.remove_white_bg_bfs(
        src,
        bg_min_rgb=241,
        bg_max_chroma=14,
        clear_top_left_wm=(int(sw * 0.36), int(sh * 0.048)),
        clear_bot_left_wm=(int(sw * 0.32), int(sh * 0.045)),
        pad=10,
        remove_interior_holes=remove_interior_holes,
    )
    if cut.width > 1200 or cut.height > 1200:
        sc = 1200.0 / max(cut.width, cut.height)
        cut = cut.resize((int(cut.width * sc), int(cut.height * sc)), Image.Resampling.LANCZOS)
    cut.save(out_path)
    print(f"Saved {out_path.relative_to(ROOT_DIR)} ({cut.width}x{cut.height})")
    return cut


def crop_box_cover(src_path: Path, out_path: Path) -> Image.Image:
    rgb = np.array(Image.open(src_path).convert("RGB"))
    # Detect rows/cols containing non-white box artwork
    non_white = rgb.min(axis=2) < 245
    row_has = non_white.sum(axis=1) > (rgb.shape[1] * 0.05)
    col_has = non_white.sum(axis=0) > (rgb.shape[0] * 0.05)
    ys = np.where(row_has)[0]
    xs = np.where(col_has)[0]
    if len(ys) == 0 or len(xs) == 0:
        raise RuntimeError("Could not detect box cover bounds")
    y0, y1 = int(ys[0]), int(ys[-1]) + 1
    x0, x1 = int(xs[0]), int(xs[-1]) + 1
    cropped = Image.fromarray(rgb[y0:y1, x0:x1], mode="RGB").convert("RGBA")
    cropped.save(out_path)
    print(f"Saved {out_path.relative_to(ROOT_DIR)} ({cropped.width}x{cropped.height}, crop={x0}:{x1},{y0}:{y1})")
    return cropped


def main() -> int:
    CUTOUT_DIR.mkdir(parents=True, exist_ok=True)
    toro = extract_unit(
        EX01_DIR / "EX01-U02-torohachi.jpg",
        CUTOUT_DIR / "EX01-U02-torohachi-cutout.png",
        remove_interior_holes=True,
    )
    delta = extract_unit(
        EX01_DIR / "EX01-U03-delta-plus.jpg",
        CUTOUT_DIR / "EX01-U03-delta-plus-cutout.png",
        remove_interior_holes=True,
    )
    unicorn = Image.open(CUTOUT_DIR / "EX01-U01-unicorn-color.png").convert("RGBA")
    box = crop_box_cover(
        EX01_DIR / "EX01-box-cover.jpg",
        CUTOUT_DIR / "EX01-box-cover-cropped.png",
    )

    # Dark-navy QA sheet (2x2)
    cw, ch = 640, 540
    sheet = Image.new("RGBA", (cw * 2, ch * 2), (9, 13, 22, 255))
    emc.paste_fit(sheet, toro, (20, 20, cw - 40, ch - 40))
    emc.paste_fit(sheet, unicorn, (cw + 20, 20, cw - 40, ch - 40))
    emc.paste_fit(sheet, delta, (20, ch + 20, cw - 40, ch - 40))
    emc.paste_fit(sheet, box, (cw + 20, ch + 20, cw - 40, ch - 40))
    qa_out = CUTOUT_DIR / "qa_ex01_trio_dark.png"
    sheet.convert("RGB").save(qa_out)
    print(f"Saved QA sheet: {qa_out.relative_to(ROOT_DIR)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
