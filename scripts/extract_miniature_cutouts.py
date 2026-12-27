"""
Extract clean transparent RGBA cutouts from official white-background Bandai miniature photos.
Uses edge-connected BFS flood-fill (preserving RX-78-2 white interior armor!) + 1-pixel edge
de-fringing. Zero Pillow `draw.text()` calls (image masking only).
"""

from __future__ import annotations

from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

ROOT_DIR = Path(__file__).resolve().parents[1]
REF_DIR = ROOT_DIR / "assets" / "miniature-references" / "ST01"
OUT_DIR = ROOT_DIR / "assets" / "miniature-references" / "cutouts"


def remove_white_bg_bfs(
    img: Image.Image,
    bg_min_rgb: int = 242,
    bg_max_chroma: int = 14,
    clear_top_left_wm: tuple[int, int] = (720, 95),
    clear_bot_left_wm: tuple[int, int] = (620, 90),
    pad: int = 8,
    remove_interior_holes: bool = False,
) -> Image.Image:
    """Remove border-connected near-white background while keeping white interior armor intact."""
    rgb = np.array(img.convert("RGB"), dtype=np.uint8)
    h, w, _ = rgb.shape

    # Paint out Bandai white-border watermarks on working copy before BFS
    tl_w, tl_h = clear_top_left_wm
    bl_w, bl_h = clear_bot_left_wm
    rgb[:tl_h, :tl_w] = 255
    rgb[h - bl_h :, :bl_w] = 255

    min_c = rgb.min(axis=2)
    max_c = rgb.max(axis=2)
    is_bg_candidate = (min_c >= bg_min_rgb) & ((max_c - min_c) <= bg_max_chroma)

    visited = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()

    # Seed from all 4 borders
    for x in range(w):
        if is_bg_candidate[0, x] and not visited[0, x]:
            visited[0, x] = True
            q.append((0, x))
        if is_bg_candidate[h - 1, x] and not visited[h - 1, x]:
            visited[h - 1, x] = True
            q.append((h - 1, x))
    for y in range(h):
        if is_bg_candidate[y, 0] and not visited[y, 0]:
            visited[y, 0] = True
            q.append((y, 0))
        if is_bg_candidate[y, w - 1] and not visited[y, w - 1]:
            visited[y, w - 1] = True
            q.append((y, w - 1))

    # 4-connected BFS (prevents leaking diagonally through thin dark panel lines)
    while q:
        cy, cx = q.popleft()
        if cy > 0 and not visited[cy - 1, cx] and is_bg_candidate[cy - 1, cx]:
            visited[cy - 1, cx] = True
            q.append((cy - 1, cx))
        if cy + 1 < h and not visited[cy + 1, cx] and is_bg_candidate[cy + 1, cx]:
            visited[cy + 1, cx] = True
            q.append((cy + 1, cx))
        if cx > 0 and not visited[cy, cx - 1] and is_bg_candidate[cy, cx - 1]:
            visited[cy, cx - 1] = True
            q.append((cy, cx - 1))
        if cx + 1 < w and not visited[cy, cx + 1] and is_bg_candidate[cy, cx + 1]:
            visited[cy, cx + 1] = True
            q.append((cy, cx + 1))

    # Remove enclosed pure-white gaps (between legs / flight peg / wing struts) ONLY on non-white units.
    # For RX-78-2 (white armor), keep remove_interior_holes=False so painted white panels stay 100% solid.
    if remove_interior_holes:
        hole_seed = (min_c >= 248) & ((max_c - min_c) <= 10) & (~visited)
        hy, hx = np.where(hole_seed)
        hq: deque[tuple[int, int]] = deque()
        for y, x in zip(hy.tolist(), hx.tolist()):
            visited[y, x] = True
            hq.append((y, x))
        while hq:
            cy, cx = hq.popleft()
            if cy > 0 and not visited[cy - 1, cx] and is_bg_candidate[cy - 1, cx]:
                visited[cy - 1, cx] = True
                hq.append((cy - 1, cx))
            if cy + 1 < h and not visited[cy + 1, cx] and is_bg_candidate[cy + 1, cx]:
                visited[cy + 1, cx] = True
                hq.append((cy + 1, cx))
            if cx > 0 and not visited[cy, cx - 1] and is_bg_candidate[cy, cx - 1]:
                visited[cy, cx - 1] = True
                hq.append((cy, cx - 1))
            if cx + 1 < w and not visited[cy, cx + 1] and is_bg_candidate[cy, cx + 1]:
                visited[cy, cx + 1] = True
                hq.append((cy, cx + 1))

    alpha = np.where(visited, 0, 255).astype(np.uint8)

    # 1-pixel edge de-fringing: smooth foreground pixels directly adjacent to background
    bg_dilated = np.zeros_like(visited)
    bg_dilated[1:, :] |= visited[:-1, :]
    bg_dilated[:-1, :] |= visited[1:, :]
    bg_dilated[:, 1:] |= visited[:, :-1]
    bg_dilated[:, :-1] |= visited[:, 1:]

    edge_fg = (~visited) & bg_dilated
    edge_min = min_c[edge_fg].astype(np.float32)
    edge_chroma = (max_c[edge_fg] - min_c[edge_fg]).astype(np.float32)
    bright_neutral = (edge_min > 205) & (edge_chroma < 28)
    new_edge_alpha = np.full(edge_min.shape, 255.0, dtype=np.float32)
    fade = np.clip((248.0 - edge_min) / (248.0 - 205.0), 0.12, 1.0)
    new_edge_alpha = np.where(bright_neutral, fade * 255.0, new_edge_alpha)
    alpha[edge_fg] = new_edge_alpha.astype(np.uint8)

    # Slightly darken semi-transparent white fringe pixels so they blend cleanly on obsidian #08080A
    out_rgb = rgb.astype(np.float32)
    fringe_mask = (~visited) & bg_dilated & (min_c > 215) & ((max_c - min_c) < 28)
    out_rgb[fringe_mask] *= 0.62
    out_rgb = np.clip(out_rgb, 0, 255).astype(np.uint8)

    # 2nd-pass gentle de-halo on inner pixels touching fringe
    out_rgba = np.dstack([out_rgb, alpha])
    res = Image.fromarray(out_rgba, mode="RGBA")

    # Tight crop with padding
    bbox = res.getbbox()
    if bbox is None:
        raise RuntimeError("Empty cutout mask!")
    x0 = max(0, bbox[0] - pad)
    y0 = max(0, bbox[1] - pad)
    x1 = min(w, bbox[2] + pad)
    y1 = min(h, bbox[3] + pad)
    return res.crop((x0, y0, x1, y1))


def make_defeated_greyscale(cutout: Image.Image, brightness: float = 0.45) -> Image.Image:
    arr = np.array(cutout, dtype=np.float32)
    r, g, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    # Slight cool charcoal tint + darkened brightness
    out = np.stack([lum * brightness * 0.94, lum * brightness * 0.96, lum * brightness * 1.02, a], axis=-1)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), mode="RGBA")


def make_ally_silhouette(cutout: Image.Image, tint_rgb: tuple[int, int, int] = (72, 138, 198), mix: float = 0.68) -> Image.Image:
    """Create a cool-slate/blue-tinted generic ally miniature cutout (unnamed silhouette style)."""
    arr = np.array(cutout, dtype=np.float32)
    r, g, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
    # Keep sculpt shading crisp while removing recognizable unit paint colors
    base_v = np.clip(lum * 1.08, 0.08, 1.0)
    tr, tg, tb = tint_rgb
    nr = (lum * 255.0) * (1.0 - mix) + (tr * base_v) * mix
    ng = (lum * 255.0) * (1.0 - mix) + (tg * base_v) * mix
    nb = (lum * 255.0) * (1.0 - mix) + (tb * base_v) * mix
    out = np.stack([nr, ng, nb, a * 0.92], axis=-1)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), mode="RGBA")


def paste_fit(canvas: Image.Image, img: Image.Image, box: tuple[int, int, int, int]) -> None:
    bx, by, bw, bh = box
    scale = min(bw / img.width, bh / img.height)
    nw, nh = max(1, int(img.width * scale)), max(1, int(img.height * scale))
    resized = img.resize((nw, nh), Image.Resampling.LANCZOS)
    px = bx + (bw - nw) // 2
    py = by + (bh - nh)
    canvas.alpha_composite(resized, (px, py))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    rx = remove_white_bg_bfs(Image.open(REF_DIR / "ST01-U01-gundam-rx78-2.jpg"))
    rx_path = OUT_DIR / "ST01-U01-rx78-2-cutout.png"
    rx.save(rx_path)
    print(f"Saved {rx_path.relative_to(ROOT_DIR)} ({rx.width}x{rx.height})")

    zaku = remove_white_bg_bfs(Image.open(REF_DIR / "ST01-U04-chars-zaku-ii.jpg"), remove_interior_holes=True)
    zaku_path = OUT_DIR / "ST01-U04-chars-zaku-ii-cutout.png"
    zaku.save(zaku_path)
    print(f"Saved {zaku_path.relative_to(ROOT_DIR)} ({zaku.width}x{zaku.height})")

    zaku_dead = make_defeated_greyscale(zaku, brightness=0.45)
    zaku_dead_path = OUT_DIR / "ST01-U04-chars-zaku-ii-defeated.png"
    zaku_dead.save(zaku_dead_path)
    print(f"Saved {zaku_dead_path.relative_to(ROOT_DIR)} ({zaku_dead.width}x{zaku_dead.height})")

    epyon = remove_white_bg_bfs(Image.open(REF_DIR / "ST01-U05-gundam-epyon-ew.jpg"), remove_interior_holes=True)
    ally1 = make_ally_silhouette(epyon, tint_rgb=(68, 152, 215), mix=0.72)
    ally1_path = OUT_DIR / "ally-silhouette-1.png"
    ally1.save(ally1_path)
    print(f"Saved {ally1_path.relative_to(ROOT_DIR)} ({ally1.width}x{ally1.height})")

    vidar = remove_white_bg_bfs(Image.open(REF_DIR / "ST01-U06-gundam-vidar.jpg"), remove_interior_holes=True)
    ally2 = make_ally_silhouette(vidar, tint_rgb=(92, 168, 224), mix=0.72)
    ally2_path = OUT_DIR / "ally-silhouette-2.png"
    ally2.save(ally2_path)
    print(f"Saved {ally2_path.relative_to(ROOT_DIR)} ({ally2.width}x{ally2.height})")

    # Build dark-background QA composite (zero text drawn!)
    qa = Image.new("RGBA", (1800, 620), (8, 8, 10, 255))
    paste_fit(qa, rx, (20, 40, 330, 540))
    paste_fit(qa, zaku, (380, 40, 330, 540))
    paste_fit(qa, zaku_dead, (740, 40, 330, 540))
    paste_fit(qa, ally1, (1100, 40, 330, 540))
    paste_fit(qa, ally2, (1450, 40, 330, 540))
    qa_path = OUT_DIR / "qa_cutouts_dark.png"
    qa.convert("RGB").save(qa_path)
    print(f"Saved QA sheet: {qa_path.relative_to(ROOT_DIR)}")


if __name__ == "__main__":
    main()
