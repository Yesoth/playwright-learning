from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.firefox.launch(headless=False)
    page = browser.new_page()
    
    try:
        page.goto("https://www.wikipedia.org/", wait_until="domcontentloaded")
        page.locator("input[id='searchInput']").fill("Banking")
        page.keyboard.press("Enter")
    
        captcha = page.locator("iframe[title*='reCAPTCHA'], iframe[src*='recaptcha']")
        if captcha.count() > 0:
            print("Google CAPTCHA detected. Complete it in the browser.")
            page.wait_for_url(
                lambda url: "google.com/search" in url and "/sorry/" not in url,
                timeout=300_000,        )
    
            page.wait_for_load_state("domcontentloaded")
    finally:
        page.wait_for_timeout(5000)
        page.screenshot(path="screenshotTitle.png", full_page=False)
        print(page.title())
        browser.close()