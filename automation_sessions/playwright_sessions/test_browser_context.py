from playwright.sync_api import expect,Page, Playwright
import pytest

def test_browser_context(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False) # created browser
    browser_context = browser.new_context() # created browser context

    page1 = browser_context.new_page() # created page1
    page2 = browser_context.new_page() # created page2

    page1.goto("https://www.hplbd.com/")
    page1.wait_for_timeout(3000)
    expect(page1).to_have_title("Healthcare Pharmaceuticals")

    page2.goto("https://www.playwright.dev/")
    page2.wait_for_timeout(3000)
    expect(page2).to_have_title("Fast and reliable end-to-end testing for modern web apps | Playwright")

def test_handle_popups(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    browser_context = browser.new_context()
    page = browser_context.new_page()
    page.goto("https://testautomationpractice.blogspot.com/")

    '''def handle_popup(popup):
        popup.wait_for_load_state()'''

    page.on("popup",lambda popup:popup.wait_for_load_state())
    page.locator("#PopUp").click()
    page.wait_for_timeout(3000)
    all_popups = browser_context.pages
    print("Total number of popups: ",len(all_popups))

    for pw in all_popups:
        print("Popup/Page title =====> ",pw.title)
        print("Popup/Page url =====> ", pw.url)
        title = pw.title()
        if "Playwright" in title:
            pw.locator(".getStarted_Sjon").click()
            pw.wait_for_timeout(3000)
            expect(pw).to_have_title("Installation | Playwright")
            pw.close() # close the playwright popup window

    page.wait_for_timeout(3000)

@pytest.mark.skip()
def test_authpopup(page:Page):
    page.goto("https://the-internet.herokuapp.com/basic_auth")
    page.wait_for_load_state()
    expect(page.locator("text=Congratulations")).to_be_visible()
    page.wait_for_timeout(3000)

# using context - we can pass username and password along with the context
def test_authpopup_context(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    browser_context = browser.new_context(http_credentials={"username":"admin","password":"admin"})
    page = browser_context.new_page()

    page.goto("https://the-internet.herokuapp.com/basic_auth")
    page.wait_for_load_state()
    expect(page.locator("text=Congratulations")).to_be_visible()
    page.wait_for_timeout(3000)

def test_handle_tabs(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    browser_context = browser.new_context()
    parent_page = browser_context.new_page()
    parent_page.goto("https://testautomationpractice.blogspot.com/")

    # register an event on handle tab
    parent_page.on("page",lambda page:page.wait_for_load_state())
    parent_page.locator("button:has-text('New Tab')").click()
    parent_page.wait_for_timeout(3000)
    all_pages = browser_context.pages
    print("Number of pages: ",len(all_pages))
    print("Title of parent page: ",all_pages[0].title)
    print("Title of child page: ",all_pages[1].title)

    child_page = all_pages[1]
    print("URL of the child page =====> ",child_page.url)

def test_handle_tabs_assignment(context):
    parent_page = context.new_page()
    parent_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    with context.expect_page() as new_page_info:
        parent_page.get_by_role("link", name="OrangeHRM, Inc").click()

    child_page = new_page_info.value
    child_page.wait_for_load_state()

    print("Number of pages:", len(context.pages))
    print("Title of parent page:", parent_page.title())
    print("Title of child page:", child_page.title())
    print("URL of child page:", child_page.url)



