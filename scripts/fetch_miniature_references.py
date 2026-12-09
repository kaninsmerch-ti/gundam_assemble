#!/usr/bin/env python3
"""
Download official Bandai Hobby Gundam Assemble miniature and accessory reference images.

Fetches each product page with a cache-busting timestamp (?t=<unix_ts>) so CloudFront
signed image URLs are fresh, validates image bytes & dimensions, and writes a manifest
to assets/miniature-references/download_manifest.json.

Usage:
    python scripts/fetch_miniature_references.py
    python scripts/fetch_miniature_references.py --set ST01
    python scripts/fetch_miniature_references.py --force
"""

from __future__ import annotations

import argparse
import html as html_mod
import json
import re
import struct
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
REF_DIR = ROOT_DIR / "assets" / "miniature-references"
MANIFEST_PATH = REF_DIR / "download_manifest.json"

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

CATALOG: list[dict[str, str]] = [
    # 17 Unit Sets
    {
        "code": "ST01",
        "category": "set",
        "bandai_item_id": "01_7197",
        "name": "GUNDAM ASSEMBLE STARTER SET 01 [ST01]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7197/",
    },
    {
        "code": "DX01",
        "category": "set",
        "bandai_item_id": "01_7198",
        "name": "GUNDAM ASSEMBLE DELUXE SET 01 [DX01]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7198/",
    },
    {
        "code": "EX01",
        "category": "set",
        "bandai_item_id": "01_7199",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 01 [EX01]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7199/",
    },
    {
        "code": "EX02",
        "category": "set",
        "bandai_item_id": "01_7200",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 02 [EX02]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7200/",
    },
    {
        "code": "PA01",
        "category": "set",
        "bandai_item_id": "01_7201",
        "name": "GUNDAM ASSEMBLE PAINT PACK 01 [PA01]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7201/",
    },
    {
        "code": "EX03",
        "category": "set",
        "bandai_item_id": "01_7202",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 03 [EX03]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7202/",
    },
    {
        "code": "EX04",
        "category": "set",
        "bandai_item_id": "01_7203",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 04 [EX04]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7203/",
    },
    {
        "code": "DX02",
        "category": "set",
        "bandai_item_id": "01_7204",
        "name": "GUNDAM ASSEMBLE DELUXE SET 02 [DX02]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7204/",
    },
    {
        "code": "EX05",
        "category": "set",
        "bandai_item_id": "01_7205",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 05 [EX05]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7205/",
    },
    {
        "code": "EX06",
        "category": "set",
        "bandai_item_id": "01_7327",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 06 [EX06]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7327/",
    },
    {
        "code": "EX07",
        "category": "set",
        "bandai_item_id": "01_7328",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 07 [EX07]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7328/",
    },
    {
        "code": "EX08",
        "category": "set",
        "bandai_item_id": "01_7329",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 08 [EX08]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7329/",
    },
    {
        "code": "SC01",
        "category": "set",
        "bandai_item_id": "01_7330",
        "name": "GUNDAM ASSEMBLE SCENARIO PACK 01 [SC01]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7330/",
    },
    {
        "code": "EX09",
        "category": "set",
        "bandai_item_id": "01_7331",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 09 [EX09]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7331/",
    },
    {
        "code": "DX03",
        "category": "set",
        "bandai_item_id": "01_7332",
        "name": "GUNDAM ASSEMBLE DELUXE SET 03 [DX03]",
        "product_url": "https://global.bandai-hobby.net/en-us/item/01_7332/",
    },
    {
        "code": "EX10",
        "category": "set",
        "bandai_item_id": "01_7526",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 10 [EX10] Mobile Suit Z Gundam",
        "product_url": "https://bandai-hobby.net/item/01_7526/",
    },
    {
        "code": "EX11",
        "category": "set",
        "bandai_item_id": "01_7527",
        "name": "GUNDAM ASSEMBLE EXPANSION PACK 11 [EX11] Mobile Suit Gundam RG XARX-ZERO",
        "product_url": "https://bandai-hobby.net/item/01_7527/",
    },
    # 7 Tabletop Accessories
    {
        "code": "GM01",
        "category": "accessory",
        "bandai_item_id": "01_7520",
        "name": "GUNDAM ASSEMBLE OFFICIAL GAME MAP 01 [GM01] Ground Area",
        "product_url": "https://bandai-hobby.net/item/01_7520/",
    },
    {
        "code": "GM02",
        "category": "accessory",
        "bandai_item_id": "01_7521",
        "name": "GUNDAM ASSEMBLE OFFICIAL GAME MAP 02 [GM02] Space Area",
        "product_url": "https://bandai-hobby.net/item/01_7521/",
    },
    {
        "code": "TL01",
        "category": "accessory",
        "bandai_item_id": "01_7522",
        "name": "GUNDAM ASSEMBLE OFFICIAL TIMELINE 01 [TL01] Mobile Suit Gundam",
        "product_url": "https://bandai-hobby.net/item/01_7522/",
    },
    {
        "code": "TL02",
        "category": "accessory",
        "bandai_item_id": "01_7523",
        "name": "GUNDAM ASSEMBLE OFFICIAL TIMELINE 02 [TL02] Mobile Suit Gundam SEED",
        "product_url": "https://bandai-hobby.net/item/01_7523/",
    },
    {
        "code": "TO01",
        "category": "accessory",
        "bandai_item_id": "01_7524",
        "name": "GUNDAM ASSEMBLE OFFICIAL TOKEN 01 [TO01] Damage & Energy",
        "product_url": "https://bandai-hobby.net/item/01_7524/",
    },
    {
        "code": "TO02",
        "category": "accessory",
        "bandai_item_id": "01_7525",
        "name": "GUNDAM ASSEMBLE OFFICIAL TOKEN 02 [TO02] Victory Point",
        "product_url": "https://bandai-hobby.net/item/01_7525/",
    },
    {
        "code": "TE01",
        "category": "accessory",
        "bandai_item_id": "01_7528",
        "name": "GUNDAM ASSEMBLE TERRAIN PACK 01 [TE01] Rocky Area",
        "product_url": "https://bandai-hobby.net/item/01_7528/",
    },
]


def fetch_bytes(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def detect_image_info(data: bytes) -> tuple[str, int | None, int | None]:
    """Validate JPEG/PNG magic bytes and extract (ext, width, height)."""
    if len(data) <= 5000:
        raise ValueError(f"Downloaded payload too small ({len(data)} bytes)")

    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return ".png", w, h

    if data.startswith(b"\xff\xd8\xff"):
        idx = 2
        n = len(data)
        while idx < n - 1:
            if data[idx] != 0xFF:
                idx += 1
                continue
            marker = data[idx + 1]
            idx += 2
            if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
                continue
            if idx + 2 > n:
                break
            seg_len = struct.unpack(">H", data[idx : idx + 2])[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                if idx + 7 <= n:
                    h, w = struct.unpack(">HH", data[idx + 3 : idx + 7])
                    return ".jpg", w, h
                break
            idx += seg_len
        return ".jpg", None, None

    raise ValueError(f"Unsupported image header: {data[:16]!r}")


def extract_gallery_urls(page_html: str) -> list[str]:
    raw_urls = re.findall(r'data-fancybox="images"><img src="([^"]+)"', page_html)
    seen: set[str] = set()
    unique: list[str] = []
    for raw in raw_urls:
        unescaped = html_mod.unescape(raw)
        base_path = unescaped.split("?")[0]
        if base_path not in seen:
            seen.add(base_path)
            unique.append(unescaped)
    return unique


def target_dir_for(entry: dict[str, str]) -> Path:
    if entry["category"] == "accessory":
        return REF_DIR / "accessories" / entry["code"]
    return REF_DIR / entry["code"]


def download_entry(entry: dict[str, str], force: bool = False) -> dict:
    code = entry["code"]
    out_dir = target_dir_for(entry)
    out_dir.mkdir(parents=True, exist_ok=True)

    existing_images = sorted(
        p for p in out_dir.iterdir() if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png"}
    )
    if existing_images and not force:
        files_info = []
        for idx, img_path in enumerate(existing_images, 1):
            data = img_path.read_bytes()
            ext, w, h = detect_image_info(data)
            files_info.append(
                {
                    "gallery_index": idx,
                    "path": img_path.relative_to(ROOT_DIR).as_posix(),
                    "bytes": len(data),
                    "width": w,
                    "height": h,
                }
            )
        print(f"[{code}] skipped (already has {len(existing_images)} images; pass --force to re-download)")
        return {**entry, "files": files_info}

    cache_bust_url = f"{entry['product_url']}?t={int(time.time())}"
    page_html = fetch_bytes(cache_bust_url).decode("utf-8", "ignore")
    img_urls = extract_gallery_urls(page_html)
    if not img_urls:
        raise RuntimeError(f"[{code}] No gallery images found at {cache_bust_url}")

    files_info = []
    for idx, img_url in enumerate(img_urls, 1):
        data = fetch_bytes(img_url)
        ext, w, h = detect_image_info(data)
        dest = out_dir / f"{code}_{idx:02d}{ext}"
        dest.write_bytes(data)
        rel_path = dest.relative_to(ROOT_DIR).as_posix()
        files_info.append(
            {
                "gallery_index": idx,
                "path": rel_path,
                "bytes": len(data),
                "width": w,
                "height": h,
            }
        )
        print(f"  [{code}] {idx}/{len(img_urls)} -> {rel_path} ({w}x{h}, {len(data):,} bytes)")

    return {**entry, "files": files_info}


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch official Bandai Hobby Gundam Assemble reference images.")
    parser.add_argument("--set", dest="set_code", help="Only fetch a single set/accessory code (e.g. ST01, GM01).")
    parser.add_argument("--force", action="store_true", help="Re-download even if images already exist locally.")
    args = parser.parse_args()

    REF_DIR.mkdir(parents=True, exist_ok=True)
    targets = CATALOG
    if args.set_code:
        targets = [e for e in CATALOG if e["code"].upper() == args.set_code.upper()]
        if not targets:
            print(f"Unknown code: {args.set_code}", file=sys.stderr)
            return 1

    existing_manifest: dict[str, dict] = {}
    if MANIFEST_PATH.exists():
        try:
            old = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
            for item in old.get("items", []):
                existing_manifest[item["code"]] = item
        except Exception:
            pass

    failures: list[str] = []
    for entry in targets:
        try:
            result = download_entry(entry, force=args.force)
            existing_manifest[entry["code"]] = result
        except Exception as exc:
            failures.append(f"{entry['code']}: {exc}")
            print(f"[{entry['code']}] ERROR: {exc}", file=sys.stderr)

    ordered_items = [existing_manifest[e["code"]] for e in CATALOG if e["code"] in existing_manifest]
    total_images = sum(len(item.get("files", [])) for item in ordered_items)
    manifest = {
        "updated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "total_items": len(ordered_items),
        "total_images": total_images,
        "items": ordered_items,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nDone: {len(ordered_items)} items, {total_images} images saved. Manifest -> {MANIFEST_PATH.relative_to(ROOT_DIR).as_posix()}")

    if failures:
        print("Failures:", failures, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
