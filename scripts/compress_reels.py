#!/usr/bin/env python3
"""Comprime thumbnails de reels para carga móvil más rápida."""

from __future__ import annotations

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
REELS_DIR = ROOT / "assets" / "images" / "reels"
MAX_WIDTH = 480
QUALITY = 72


def compress(path: Path) -> None:
    before = path.stat().st_size
    with Image.open(path) as img:
        if img.mode not in ("RGB", "L"):
            img = img.convert("RGB")
        w, h = img.size
        if w > MAX_WIDTH:
            new_h = round(h * MAX_WIDTH / w)
            img = img.resize((MAX_WIDTH, new_h), Image.Resampling.LANCZOS)
        img.save(path, "JPEG", quality=QUALITY, optimize=True, progressive=True)
    after = path.stat().st_size
    pct = (1 - after / before) * 100 if before else 0
    print(f"{path.name}: {before // 1024} KB -> {after // 1024} KB ({pct:.0f}% menos)")


def main() -> None:
    files = sorted(REELS_DIR.glob("reel-*.jpg"))
    if not files:
        print("No hay reels en", REELS_DIR)
        return
    total_before = sum(f.stat().st_size for f in files)
    for f in files:
        compress(f)
    total_after = sum(f.stat().st_size for f in files)
    print(f"\nTotal: {total_before // 1024} KB -> {total_after // 1024} KB")


if __name__ == "__main__":
    main()
