"""Render PNG previews of the surface style guide.

Writes surface/style-guide/style-guide.png (full page) and
surface/style-guide/assistant-hd.png (the applied My assistant screen).
Fonts load from Google Fonts, so the renderer needs network access.
Set CHROMIUM_PATH to use a specific Chromium binary.
"""

import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "surface" / "style-guide"


def main() -> None:
    with sync_playwright() as p:
        executable = os.environ.get("CHROMIUM_PATH")
        browser = p.chromium.launch(executable_path=executable) if executable else p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        page.goto((GUIDE / "style-guide.html").as_uri())
        page.wait_for_load_state("networkidle")
        page.evaluate("document.fonts.ready")
        page.screenshot(path=str(GUIDE / "style-guide.png"), full_page=True)
        page.locator(".screen").screenshot(path=str(GUIDE / "assistant-hd.png"))
        browser.close()


if __name__ == "__main__":
    main()
