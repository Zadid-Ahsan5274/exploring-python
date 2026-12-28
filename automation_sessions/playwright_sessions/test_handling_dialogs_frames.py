from playwright.sync_api import Page, expect

def test_simple_dialog(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(2000)

    def handle_dialog(dialog):
        dialog.accept()

    page.on("dialog",handle_dialog) # registering an event
    page.wait_for_timeout(3000)
    page.locator("#alertBtn").click() # clicking the button which will open the dialog
    page.wait_for_timeout(3000)

def test_simple_dialog2(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(2000)

    # using lambda function
    page.on("dialog",lambda dialog:dialog.accept()) # registering an event
    page.wait_for_timeout(3000)
    page.locator("#alertBtn").click() # clicking the button which will open the dialog
    page.wait_for_timeout(3000)


def test_confirmation_dialog(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(2000)

    # page.on("dialog", lambda dialog: dialog.accept())
    page.on("dialog", lambda dialog: dialog.dismiss())
    page.wait_for_timeout(2000)
    page.locator("#confirmBtn").click()
    page.wait_for_timeout(5000)
    text = page.locator("#demo").inner_text()
    print("Output text =====> ",text)
    # expect(page.locator("#demo")).to_have_text("You pressed OK!") # -----> If dialog accepted, then OK
    expect(page.locator("#demo")).to_have_text("You pressed Cancel!") # -----> If dialog rejected, then Cancel
    page.wait_for_timeout(3000)

def test_prompt_dialog(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.on("dialog", lambda dialog: dialog.accept('John Doe'))
    page.locator("#promptBtn").click()  # Clicking the button which will open the dialog
    text = page.locator("#demo").inner_text()
    print("Output text =====> ",text)
    expect(page.locator("#demo")).to_contain_text("John Doe")
    page.wait_for_timeout(3000)

