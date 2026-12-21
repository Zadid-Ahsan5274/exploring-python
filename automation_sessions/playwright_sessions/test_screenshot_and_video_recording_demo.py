from playwright.sync_api import Playwright, expect, Page

def test_record_video(playwright:Playwright):
    browser = playwright.chromium.launch()
    browser_context = browser.new_context(
        record_video_dir="videos/",
        record_video_size={"width": 1024, "height": 768}
    )
    page = browser_context.new_page()
    page.goto("https://www.demoblaze.com/")
    page.click("#login2")
    page.fill("#loginusername","pavanol")
    page.fill("#loginpassword","test@123")
    page.get_by_role("button", name="Log in").click()
    page.wait_for_timeout(3000)
    expect(page.locator("#logout2")).to_be_visible()
    expect(page.locator("#nameofuser")).to_be_visible()

def test_screenshots_demo(page:Page):
    page.goto("https://demowebshop.tricentis.com/")

    # Page screenshot(partially/visible)
    page.screenshot(path="screenshots/homepage.png")

    # Full page screenshot

    # Element/Specific section of the page

