import openpyxl
from playwright.sync_api import Page,expect
import pytest, json, csv

search_items = ["laptop","Gift card","smartphone","monitor"]

@pytest.mark.parametrize("search_item",search_items)
def test_search_item(search_item,page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    page.locator("#small-searchterms").fill(search_item) # we need to pass item names
    page.locator("//input[@value='Search' and @type='submit']").nth(0).click()

    # Assertion
    first_result = page.locator("h2 a").nth(0)
    expect(first_result).to_contain_text(search_item,ignore_case=True)

login_test_data = [
    ("laura.taylor123@example.com","test123","valid"),
    ("invaliduser@example.com","test321","invalid"),
    ("validuser@example.com","testxyz","invalid"),
    ("","","invalid")
]

@pytest.mark.parametrize("email,password,validity",login_test_data)
def test_login_data_driven(email,password,validity,page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    # Navigate to login page
    page.get_by_role("link", name="Log in").click()
    # Fill the login form
    page.fill("#Email",email)
    page.fill("#Password",password)
    page.click("//input[@type='submit' and @value='Log in']")

    # validation
    if validity == "valid":
        logout_link = page.locator("//a[contains(.,'Log out')]")
        expect(logout_link).to_be_visible(timeout=3000)
    else:
        error_message = page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=3000) # checking error message
        expect(page).to_have_url("https://demowebshop.tricentis.com/login")

# Read json file
file = open("automation_sessions/playwright_sessions/test_data/data.json","r")
login_data = json.load(file)

@pytest.mark.parametrize("email,password,validity",[
    (data["email"],data["password"],data["validity"])
    for data in login_data])
def test_data_driven_external_json_file(email,password,validity,page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    # Navigate to login page
    page.get_by_role("link", name="Log in").click()
    # Fill the login form
    page.fill("#Email", email)
    page.fill("#Password", password)
    page.click("//input[@type='submit' and @value='Log in']")

    # validation
    if validity == "valid":
        logout_link = page.locator("//a[contains(.,'Log out')]")
        expect(logout_link).to_be_visible(timeout=3000)
    else:
        error_message = page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=3000)  # checking error message
        expect(page).to_have_url("https://demowebshop.tricentis.com/login")

login_data_test = [] # empty list

# read csv file
login_data_file_csv = open("automation_sessions/playwright_sessions/test_data/data.csv",newline='',encoding='utf-8')
reader = csv.DictReader(login_data_file_csv)
for row in reader:
    login_data_test.append((row["email"],row["password"],row["validity"]))

@pytest.mark.parametrize("email,password,validity",login_data_test)
def test_data_driven_external_csv_file(email,password,validity,page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    # Navigate to login page
    page.get_by_role("link", name="Log in").click()
    # Fill the login form
    page.fill("#Email", email)
    page.fill("#Password", password)
    page.click("//input[@type='submit' and @value='Log in']")

    # validation
    if validity == "valid":
        logout_link = page.locator("//a[contains(.,'Log out')]")
        expect(logout_link).to_be_visible(timeout=3000)
    else:
        error_message = page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=3000)  # checking error message
        expect(page).to_have_url("https://demowebshop.tricentis.com/login")

# reading data from excel
login_data_excel = []
workbook = openpyxl.load_workbook("automation_sessions/playwright_sessions/test_data/data.xlsx")
sheet = workbook.active # or worksheet["Sheetname"]

# reading data from excel sheet using for loop
for row in sheet.iter_rows(min_row=2,values_only=True):
    email,password,validity = row
    login_data_excel.append((str(email or ""),str(password or ""),str(validity or "")))

workbook.close()

@pytest.mark.parametrize("email,password,validity",login_data_excel)
def test_data_driven_external_excel_file(email,password,validity,page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    # Navigate to login page
    page.get_by_role("link", name="Log in").click()
    # Fill the login form
    page.fill("#Email", email)
    page.fill("#Password", password)
    page.click("//input[@type='submit' and @value='Log in']")

    # validation
    if validity == "valid":
        logout_link = page.locator("//a[contains(.,'Log out')]")
        expect(logout_link).to_be_visible(timeout=3000)
    else:
        error_message = page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=3000)  # checking error message
        expect(page).to_have_url("https://demowebshop.tricentis.com/login")