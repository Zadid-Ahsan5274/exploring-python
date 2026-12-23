from playwright.sync_api import Playwright, expect

def test_capture_trace(playwright:Playwright):
    browser = playwright.chromium.launch()
    browser_context = browser.new_context()

    # starting the trace
    browser_context.tracing.start(screenshots=True,snapshots=True)

    page = browser_context.new_page()

    page.goto("https://www.demoblaze.com/")
    page.click("#login2")
    page.fill("#loginusername","pavanol")
    page.fill("#loginpassword","test@123")
    page.get_by_role("button", name="Log in").click()
    page.wait_for_timeout(3000)
    expect(page.locator("#logout2")).to_be_visible()
    expect(page.locator("#nameofuser")).to_be_visible()

    # stopping the trace
    browser_context.tracing.stop(path="trace.zip")