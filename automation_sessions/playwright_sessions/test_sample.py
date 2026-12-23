from playwright.sync_api import Page, expect

def test_url(page:Page):
    page.goto("https://www.demoblaze.com/")
    expect(page).to_have_url("https://www.demoblaze.com/")

def test_title(page:Page):
    page.goto("https://www.demoblaze.com/")
    expect(page).to_have_title("STORE")

def test_login(page:Page):
    page.goto("https://www.demoblaze.com/")
    page.click("#login2")
    page.fill("#loginusername","pavanol")
    page.fill("#loginpassword","test@123")
    page.get_by_role("button", name="Log in").click()
    page.wait_for_timeout(3000)
    expect(page.locator("#logout2")).to_be_visible()
    expect(page.locator("#nameofuser")).to_be_visible()