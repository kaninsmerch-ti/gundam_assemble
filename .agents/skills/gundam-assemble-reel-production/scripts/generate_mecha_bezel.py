"""
Generate a reusable 1080x1920 RGBA mecha tech-grid bezel overlay for framing
16:9 / 4:3 clips cleanly inside Band 2 (Y: 472-1080 px) without black bars.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[4]
DEFAULT_OUT = ROOT_DIR / "assets" / "overlays" / "mecha-tech-bezel-9x16.png"

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]


def find_browser() -> Path:
    for p in EDGE_CANDIDATES:
        if p.exists():
            return p
    raise FileNotFoundError("Microsoft Edge or Chrome not found.")


BEZEL_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1080px;
    height: 1920px;
    background: transparent !important;
    overflow: hidden;
  }
  .canvas {
    position: relative;
    width: 1080px;
    height: 1920px;
    background: transparent;
  }
  .panel {
    position: absolute;
    left: 0;
    width: 1080px;
    background-color: #071920;
    background-image:
      repeating-linear-gradient(
        90deg,
        rgba(45, 212, 191, 0.065) 0px,
        rgba(45, 212, 191, 0.065) 2px,
        transparent 2px,
        transparent 22px
      ),
      linear-gradient(
        90deg,
        rgba(8, 30, 38, 0.94) 0%,
        rgba(14, 48, 60, 0.72) 22%,
        rgba(10, 36, 46, 0.65) 50%,
        rgba(14, 48, 60, 0.72) 78%,
        rgba(8, 30, 38, 0.94) 100%
      );
  }
  .panel-top {
    top: 0;
    height: 472px;
    border-bottom: 2px solid rgba(56, 189, 248, 0.65);
    box-shadow: inset 0 -18px 28px rgba(0, 0, 0, 0.45);
  }
  .panel-bottom {
    top: 1080px;
    height: 840px;
    border-top: 2px solid rgba(56, 189, 248, 0.65);
    box-shadow: inset 0 18px 28px rgba(0, 0, 0, 0.45);
  }
  .mech-notch {
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    width: 320px;
    height: 10px;
    background: linear-gradient(90deg, transparent, rgba(45, 212, 191, 0.65), transparent);
  }
  .panel-top .mech-notch { bottom: 0; }
  .panel-bottom .mech-notch { top: 0; }

  .side-rail {
    position: absolute;
    top: 472px;
    height: 608px;
    width: 6px;
    background: linear-gradient(
      180deg,
      rgba(56, 189, 248, 0.42),
      rgba(45, 212, 191, 0.12) 50%,
      rgba(56, 189, 248, 0.42)
    );
  }
  .side-rail.left { left: 0; }
  .side-rail.right { right: 0; }

  .bracket {
    position: absolute;
    width: 44px;
    height: 44px;
    pointer-events: none;
    filter: drop-shadow(0 0 6px rgba(45, 212, 191, 0.45));
  }
  .b-tl {
    top: 432px;
    left: 24px;
    border-left: 5px solid #2dd4bf;
    border-bottom: 5px solid #2dd4bf;
  }
  .b-tr {
    top: 432px;
    right: 24px;
    border-right: 5px solid #2dd4bf;
    border-bottom: 5px solid #2dd4bf;
  }
  .b-bl {
    top: 1076px;
    left: 24px;
    border-left: 5px solid #2dd4bf;
    border-top: 5px solid #2dd4bf;
  }
  .b-br {
    top: 1076px;
    right: 24px;
    border-right: 5px solid #2dd4bf;
    border-top: 5px solid #2dd4bf;
  }
</style>
</head>
<body>
  <div class="canvas">
    <div class="panel panel-top">
      <div class="mech-notch"></div>
    </div>
    <div class="panel panel-bottom">
      <div class="mech-notch"></div>
    </div>
    <div class="side-rail left"></div>
    <div class="side-rail right"></div>
    <div class="bracket b-tl"></div>
    <div class="bracket b-tr"></div>
    <div class="bracket b-bl"></div>
    <div class="bracket b-br"></div>
  </div>
</body>
</html>
"""


def generate_bezel(out_path: Path) -> None:
    browser = find_browser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_dir = Path(tempfile.mkdtemp(prefix="ga_bezel_"))
    try:
        html_file = tmp_dir / "bezel.html"
        profile_dir = tmp_dir / "profile"
        html_file.write_text(BEZEL_HTML, encoding="utf-8")
        cmd = [
            str(browser),
            "--headless",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={profile_dir}",
            "--window-size=1080,1920",
            "--default-background-color=00000000",
            "--allow-file-access-from-files",
            f"--screenshot={out_path.resolve()}",
            html_file.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if res.returncode != 0 or not out_path.exists():
            raise RuntimeError(f"Edge render failed for {out_path.name}: {res.stderr}")
        print(f"Rendered {out_path} ({out_path.stat().st_size:,} bytes)")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate 1080x1920 mecha tech-grid bezel PNG.")
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="Output PNG path.")
    args = parser.parse_args()
    generate_bezel(Path(args.out).resolve())


if __name__ == "__main__":
    main()
