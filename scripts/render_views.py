"""Render PNG previews of the surface HD views.

Writes the desktop set to surface/views/desktop/ (1440 px wide), the mobile
set to surface/views/mobile/ (390 px wide) and a phone-frame overview of the
mobile set to surface/views/mobile-gallery-iphone.png.
Fonts load from Google Fonts, so the renderer needs network access.
Set CHROMIUM_PATH to use a specific Chromium binary.
"""

import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
VIEWS = ROOT / "surface" / "views"

DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}

VIEW_PAGES = [
    "onboarding", "assistant", "conversation", "settlement-intake", "settlement-data",
    "settlement-result", "referral", "case", "profile", "privacy",
]
# (folder, output name, page, query string, viewport, full page)
SHOTS = [("desktop", v, f"{v}.html", "", DESKTOP, True) for v in VIEW_PAGES]
SHOTS += [
    ("desktop", "privacy-delete", "privacy.html", "?dialog=delete-dialog", DESKTOP, False),
    ("desktop", "profile-clear", "profile.html", "?dialog=clear-dialog", DESKTOP, False),
]
SHOTS += [("mobile", v, f"{v}.html", "", MOBILE, True) for v in VIEW_PAGES]
SHOTS += [
    ("mobile", "privacy-delete", "privacy.html", "?dialog=delete-dialog", MOBILE, False),
    ("mobile", "profile-clear", "profile.html", "?dialog=clear-dialog", MOBILE, False),
    ("mobile", "menu", "conversation.html", "?drawer=1", MOBILE, False),
]


def settle(page) -> None:
    page.wait_for_load_state("networkidle")
    page.evaluate("document.fonts.ready")


def main() -> None:
    with sync_playwright() as p:
        executable = os.environ.get("CHROMIUM_PATH")
        browser = p.chromium.launch(executable_path=executable) if executable else p.chromium.launch()
        for folder, name, page_file, query, viewport, full in SHOTS:
            out = VIEWS / folder / f"{name}.png"
            out.parent.mkdir(exist_ok=True)
            page = browser.new_page(viewport=viewport, device_scale_factor=2)
            page.goto((VIEWS / page_file).as_uri() + query)
            settle(page)
            if full and viewport is MOBILE:
                # Grow the viewport to the page height so the fixed tab bar
                # and sticky actions sit at the bottom, as on a phone.
                height = page.evaluate("document.documentElement.scrollHeight")
                page.set_viewport_size({"width": viewport["width"], "height": height})
                page.wait_for_timeout(200)
                page.screenshot(path=str(out))
            else:
                page.screenshot(path=str(out), full_page=full)
            page.close()
        page = browser.new_page(viewport={"width": 2400, "height": 2200}, device_scale_factor=1)
        page.goto((VIEWS / "mobile.html").as_uri())
        settle(page)
        page.wait_for_timeout(1500)
        page.screenshot(path=str(VIEWS / "mobile-gallery-iphone.png"), full_page=True)
        browser.close()


if __name__ == "__main__":
    main()
