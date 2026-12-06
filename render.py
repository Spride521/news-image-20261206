"""Render render.html to entry.png at 1024x1024 with Playwright (local build step only).

Deterministic: fixed viewport, no network, no animations, no wall-clock use.
Run: ~/workspace/.venv-playwright/bin/python render.py
"""
import hashlib
import pathlib
import sys

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
HTML = HERE / "render.html"
OUT = HERE / "assets" / "entry.png"


def main() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1024, "height": 1024},
                                device_scale_factor=1)
        page.goto(HTML.as_uri())
        page.wait_for_timeout(400)
        page.screenshot(path=str(OUT))
        browser.close()
    data = OUT.read_bytes()
    print(f"wrote {OUT} ({len(data)} bytes)")
    print(f"sha256 {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
