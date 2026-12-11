import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from pages.google_page import Googlepage

with sync_playwright() as p:
    browser = p.chromium.launch(headless = False)
    page = browser.new_page()

    google = Googlepage(page)

    # try:
    #     page.goto("https://www.google.com", wait_until="domcontentloaded")
    #     page.locator('textarea[name="q"]').fill("banking")
    #     page.keyboard.press("Enter")

    #     page.wait_for_url(
    #         lambda url: "/search" in url or "/sorry/" in url,
    #         timeout=30_000,
    #     )

    #     captcha = page.locator("iframe[title*='reCAPTCHA'], iframe[src*='recaptcha']")
    #     if "/sorry/" in page.url or captcha.count() > 0:
    #         print("Google CAPTCHA detected. Complete it in the browser.")
    #         page.wait_for_url(
    #             lambda url: "/search" in url and "/sorry/" not in url,
    #             timeout=300_000,
    #         )

    #         page.wait_for_load_state("domcontentloaded")
    # finally:
    #     page.wait_for_timeout(5000)
    #     page.screenshot(path="screenshotTitle.png", full_page=False)
    #     print(page.title())
    #     browser.close()

    google.open()
    google.search("python")
    google.screenshot()
    page.wait_for_timeout(5000)
    browser.close()