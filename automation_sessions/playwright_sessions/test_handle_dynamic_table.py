from playwright.sync_api import Page, expect

def test_verify_chrome_cpu_load(page:Page):
    page.goto("https://practice.expandtesting.com/dynamic-table")

    # locating the table
    table = page.locator("table.table tbody")

    # Get all rows from the table
    rows = table.locator("tr").all()

    cpu_load = ""
    for row in rows:
        process_name = row.locator("td").nth(0).inner_text()
        if process_name == "Chrome":
            cpu_load = row.locator("td:has-text('%')").inner_text()
            print("CPU load of chrome: ",cpu_load)
            break
    expect(page.locator("#chrome-cpu")).to_contain_text(cpu_load)
    page.wait_for_timeout(3000)

def test_pagination_table(page:Page):
    page.goto("https://datatables.net/examples/core/basic_init/zero_configuration.html")
    has_more_pages = True
    while has_more_pages:
        rows = page.locator("#example tbody tr").all()
        for row in rows:
            print(row.inner_text())
        page.wait_for_timeout(3000)

    next_button = page.locator("button[aria-label='Next']")
    is_disabled = next_button.get_attribute("class") # extract the value of class attribute
    if "disabled" in is_disabled:
        has_more_pages = False
    else:
        next_button.click()

def test_filter_rows(page:Page):
    page.goto("https://datatables.net/examples/core/basic_init/zero_configuration.html")
    filter_dropdown = page.locator("#dt-length-0")
    filter_dropdown.select_option(label="25")

    rows = page.locator("#example tbody tr")
    print("Number of rows filtered: ",rows.count())
    expect(rows).to_have_count(25)