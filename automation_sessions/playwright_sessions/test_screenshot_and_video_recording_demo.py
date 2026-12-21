from playwright.sync_api import Playwright, expect, Page
import time, datetime

# timestamp = str(int(time.time()))
timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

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
    # page.screenshot(path=f"screenshots/homepage_{timestamp}.png")

    # Full page screenshot
    # page.screenshot(path=f"screenshots/homepage_{timestamp}.png",full_page=True)

    # Element/Specific section of the page
    logo = page.locator("//img[@alt='Tricentis Demo Web Shop']")
    logo.screenshot(path=f"screenshots/logo_{timestamp}.png")

    # Specific section
    featured_products = page.locator(".product-grid.home-page-product-grid")
    featured_products.screenshot(path=f"screenshots/featured_products_{timestamp}.png")
