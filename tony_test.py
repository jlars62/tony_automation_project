from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            channel="chrome",
            headless=False
        )

        page = browser.new_page()

        page.set_content("""
            <h1>Jordan Test Successful</h1>
            <label for="test">I can fill this in with whatever I want:</label>
            <input id="test" />
        """)

        page.locator("#test").fill("Boobs")

        page.wait_for_event("close", timeout=0)

        browser.close()

if __name__ == "__main__":
    main()

