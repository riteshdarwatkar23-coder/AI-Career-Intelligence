from playwright.sync_api import sync_playwright

def collect_jobs():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        page_title = page.title()
        browser.close()
        return page_title