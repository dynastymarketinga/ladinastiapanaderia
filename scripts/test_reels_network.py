#!/usr/bin/env python3
"""Verifica carga de thumbnails de reels en la grilla."""

from __future__ import annotations

import http.server
import socket
import sys
import threading
import time
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("Instala: pip install playwright && playwright install chromium", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def start_server(port: int) -> threading.Thread:
    handler = http.server.SimpleHTTPRequestHandler

    class QuietHandler(handler):
        def log_message(self, format, *args):
            pass

    httpd = http.server.HTTPServer(("127.0.0.1", port), QuietHandler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return thread


def collect_reel_requests(page_url: str, viewport: dict[str, int], scroll: bool) -> set[str]:
    loaded: set[str] = set()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport=viewport)
        page = context.new_page()

        def on_response(response):
            url = response.url
            if "reel-" in url and url.endswith(".jpg"):
                name = url.rsplit("/", 1)[-1]
                loaded.add(name)

        page.on("response", on_response)
        page.goto(page_url, wait_until="networkidle")
        time.sleep(1)

        if scroll:
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(2000)

        browser.close()

    return loaded


def main() -> None:
    port = free_port()
    orig_cwd = Path.cwd()
    import os

    os.chdir(ROOT)
    start_server(port)
    url = f"http://127.0.0.1:{port}/index.html"
    os.chdir(orig_cwd)

    mobile = {"width": 390, "height": 844}
    desktop = {"width": 1280, "height": 800}

    print("=== Mobile (390px) — sin scroll ===")
    m_no_scroll = collect_reel_requests(url, mobile, scroll=False)
    print("Descargados:", sorted(m_no_scroll) or "(ninguno)")

    print("\n=== Mobile (390px) — scroll hasta reels ===")
    m_scroll = collect_reel_requests(url, mobile, scroll=True)
    print("Descargados:", sorted(m_scroll) or "(ninguno)")

    print("\n=== Desktop (1280px) — scroll completo ===")
    d_scroll = collect_reel_requests(url, desktop, scroll=True)
    print(f"Total descargados: {len(d_scroll)}/6")
    print("Lista:", sorted(d_scroll))

    expected = {f"reel-{i:02d}.jpg" for i in range(1, 7)}
    missing = sorted(expected - d_scroll)
    if missing:
        print("Faltan en desktop:", missing)
        sys.exit(1)


if __name__ == "__main__":
    main()
