"""Render PNG previews of the surface HD views.

Writes one desktop PNG per view into surface/views/, plus the delete
confirmation state of Privacy and data and two mobile previews.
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

# (output name, page, query string, viewport, full page)
SHOTS = [
    ("onboarding", "onboarding.html", "", DESKTOP, True),
    ("assistant", "assistant.html", "", DESKTOP, True),
    ("conversation", "conversation.html", "", DESKTOP, True),
    ("referral", "referral.html", "", DESKTOP, True),
    ("profile", "profile.html", "", DESKTOP, True),
    ("privacy", "privacy.html", "", DESKTOP, True),
    ("privacy-delete", "privacy.html", "?dialog=delete-dialog", DESKTOP, False),
    ("assistant-mobile", "assistant.html", "", MOBILE, True),
    ("conversation-mobile", "conversation.html", "", MOBILE, True),
    ("menu-mobile", "conversation.html", "?drawer=1", MOBILE, False),
]


def main() -> None:
    with sync_playwright() as p:
        executable = os.environ.get("CHROMIUM_PATH")
        browser = p.chromium.launch(executable_path=executable) if executable else p.chromium.launch()
        for name, page_file, query, viewport, full in SHOTS:
            page = browser.new_page(viewport=viewport, device_scale_factor=2)
            page.goto((VIEWS / page_file).as_uri() + query)
            page.wait_for_load_state("networkidle")
            page.evaluate("document.fonts.ready")
            page.screenshot(path=str(VIEWS / f"{name}.png"), full_page=full)
            page.close()
        browser.close()


if __name__ == "__main__":
    main()
