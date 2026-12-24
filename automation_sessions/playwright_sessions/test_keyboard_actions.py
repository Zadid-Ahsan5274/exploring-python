from playwright.sync_api import Page, expect
import time

def test_keyboard_actions(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    input1 = page.locator("//input[@id='field1']")
    # 1. focus on input text box 1
    input1.focus()
    input1.clear()
    time.sleep(3)

    # 2. Provide the text in input1
    page.keyboard.insert_text("Welcome")
    time.sleep(3)

    # 3. Ctrl + A
    page.keyboard.press("Control+A")
    time.sleep(3)

    # 4. Ctrl + C
    page.keyboard.press("Control+C")
    time.sleep(3)

    # 5. Press tab key 2 times to navigate/focus on input2
    page.keyboard.press("Tab")

    # 6. Paste the text to the input text box 2 - Ctrl + V
    page.keyboard.press("Control+V")
    time.sleep(3)

    # 7. Press tab key 2 times to navigate/focus on input2
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")

    # 8. Ctrl + V - Paste the text inside the 3rd input box
    page.keyboard.press("Control+V")
    time.sleep(3)

    input2 = page.locator("//input[@id='field2']")
    input3 = page.locator("//input[@id='field3']")

    expect(input2).to_contain_text("Welcome",ignore_case=True)

