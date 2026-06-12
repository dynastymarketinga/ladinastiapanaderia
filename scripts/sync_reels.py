#!/usr/bin/env python3
"""Descarga thumbnails de reels IG y actualiza la grilla en index.html."""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("Instala yt-dlp: pip install yt-dlp", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]
REELS_DIR = ROOT / "assets" / "images" / "reels"
INDEX_HTML = ROOT / "index.html"

REELS = [
    "https://www.instagram.com/reel/DSTPKTJgeZ0/",
    "https://www.instagram.com/reel/DL3Je1Mv_I9/",
    "https://www.instagram.com/reel/DI1DoO5xO4y/",
    "https://www.instagram.com/reel/DLsuFJoPjki/",
    "https://www.instagram.com/p/DZN69Hoh7GB/",
    "https://www.instagram.com/p/DKzpGIxAfxv/",
]

GRID_START = '          <div class="reels-grid">'
GRID_END_MARKER = "          </div>\n          </div>\n        </div>\n      </section>"


def reel_id(url: str) -> str:
    match = re.search(r"/(?:reel|p)/([^/]+)/?", url)
    return match.group(1) if match else url


def download_thumbnails() -> None:
    REELS_DIR.mkdir(parents=True, exist_ok=True)
    total = len(REELS)

    for index, url in enumerate(REELS, start=1):
        target = REELS_DIR / f"reel-{index:02d}.jpg"
        if target.exists() and target.stat().st_size > 0:
            print(f"[{index:02d}/{total}] {reel_id(url)} SKIP (exists)")
            continue

        temp_base = REELS_DIR / f"_tmp-{index:02d}"

        ydl_opts = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
            "writethumbnail": True,
            "outtmpl": str(temp_base),
        }

        print(f"[{index:02d}/{total}] {reel_id(url)} ...", end=" ", flush=True)

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        downloaded = sorted(REELS_DIR.glob(f"_tmp-{index:02d}.*"))
        if not downloaded:
            print("FAILED (no thumbnail)")
            continue

        downloaded[0].replace(target)
        for leftover in REELS_DIR.glob(f"_tmp-{index:02d}.*"):
            leftover.unlink(missing_ok=True)

        print(f"OK -> {target.name}")


def build_grid_html() -> str:
    lines = [GRID_START]
    for index, url in enumerate(REELS, start=1):
        rid = reel_id(url)
        lines.extend(
            [
                f'          <a href="{url}" class="reel-card" target="_blank" rel="noopener noreferrer" aria-label="Ver Reel en Instagram: {rid}">',
                f'            <img class="reel-card__thumb" src="assets/images/reels/reel-{index:02d}.jpg" alt="Reel {index} — La Dinastía Panadería" width="240" height="427" loading="lazy">',
                '          </a>',
            ]
        )
    lines.append("          </div>")
    return "\n".join(lines)


def patch_index_html() -> None:
    html = INDEX_HTML.read_text(encoding="utf-8")
    pattern = re.compile(
        r'          <div class="reels-grid">\n(?:          <a href="[^"]*" class="reel-card"[^>]*>\n            <img class="reel-card__thumb"[^>]*>\n          </a>\n)+',
    )
    new_block = build_grid_html() + "\n"
    if not pattern.search(html):
        raise RuntimeError("No se encontró la grilla de reels en index.html")
    html = pattern.sub(new_block, html, count=1)
    INDEX_HTML.write_text(html, encoding="utf-8")
    print(f"index.html actualizado ({len(REELS)} reels).")


def main() -> None:
    download_thumbnails()
    patch_index_html()


if __name__ == "__main__":
    main()
