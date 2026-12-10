from playwright.sync_api import sync_playwright, expect
with sync_playwright() as p:
    browser = p.firefox.launch(headless=False)
    page = browser.new_page()

    try:
        page.goto("https://www.wikipedia.org/", wait_until = "domcontentloaded")
        page.locator("input[id='searchInput']").fill("Banking")
        page.keyboard.press("Enter")

        captcha = page.locator("iframe[title*='reCaptcha'], iframe[src*='reCaptcha']")
        if captcha.count() >0:
            print("Captcha detected, please complete it")
            page.wait_for_url(lambda url: "google.com/search" in url and "/sorry/" not in url, timeout=300_000)
            page.wait_for_event("domcontentloaded")

    finally:
        page.wait_for_timeout(5000)
        #print(page.title())
        expect(page).to_have_title("Bank - Wikipedia")
        #page.screenshot(path="screenshotTitle.png", full_page=False)
        browser.close()
