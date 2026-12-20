from playwright.sync_api import Page,expect
import pytest

@pytest.mark.meta(priority="P1", owner="Ahsan", feature="Title and URL test", story="AUTH-101")
def test_url(page:Page):
    page.goto("https://www.demoblaze.com/")
    expect(page).to_have_url("https://www.demoblaze.com/")

def test_title(page:Page):
    page.goto("https://www.demoblaze.com/")
    expect(page).to_have_title("STORE")

def test_google_search(page:Page):
    page.goto("https://www.google.com/")
    expect(page).to_have_title("Google")

def test_bing_search(page:Page):
    page.goto("https://www.bing.com/")
    expect(page).to_have_title("Bing123") # Intentionally Failed

