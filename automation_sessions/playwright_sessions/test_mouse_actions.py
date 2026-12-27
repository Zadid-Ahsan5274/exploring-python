from playwright.sync_api import Page,expect
import pytest

def test_mouse_hover(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    point_me_button = page.locator(".dropbtn")
    point_me_button.hover()
    laptops = page.locator(".dropdown-content a:nth-child(2)")
    laptops.hover()
    page.wait_for_timeout(3000)

def test_mouse_rightclick(page:Page):
    page.goto("https://swisnl.github.io/jQuery-contextMenu/demo.html")
    button = page.locator("//span[@class='context-menu-one btn btn-neutral']")
    button.click(button="right") # performs right click action - left, middle, right
    page.wait_for_timeout(3000)

def test_mouse_doubleclick(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.locator("//button[normalize-space()='Copy Text']").dblclick() # performs double click action
    page.wait_for_timeout(3000)
    expect(page.locator("//input[@id='field2']")).to_have_value("Hello World!")
    page.wait_for_timeout(3000)

def test_mouse_draganddrop(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    source = page.locator("#draggable")
    destination = page.locator("#droppable")

    # Approach 1 : Manual drag and drop using hover
    # source.hover()
    # page.mouse.down()
    # destination.hover()
    # page.mouse.up()

    # Approach 2 : drag_to()
    source.drag_to(destination)

    page.wait_for_timeout(3000)