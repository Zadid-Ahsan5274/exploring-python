from playwright.sync_api import Page, expect

def select_date(page,target_year,target_month,target_date,is_future):
    # selecting year and month from the date picker
    while True:
        current_month = page.locator(".ui-datepicker-month").text_content()
        current_year = page.locator(".ui-datepicker-year").text_content()

        if current_month == target_month and current_year == target_year:
            break
        if is_future == True:
            page.locator(".ui-datepicker-next").click() # for future date
        else:
            page.locator(".ui-datepicker-prev").click() # for past date

    all_dates = page.locator(".ui-datepicker-calendar td").all()

    # Selecting date from the date picker
    for dt in all_dates:
        date_text = dt.inner_text()
        if date_text == target_date:
            dt.click()
            break


def test_handle_jquery_date_pickers(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    date_input = page.locator("#datepicker")

    # Approach 1
    date_input.fill("12/28/2026") # mm/dd/yyyy
    expect(date_input).to_have_value("12/28/2026")

    page.wait_for_timeout(3000)
    date_input.clear()

    # Approach 2
    is_future = True
    year = "2026"
    month = "December"
    date = "16"
    date_input.click()
    select_date(page,year,month,date,is_future)
    page.wait_for_timeout(3000)
    print("Selected date =====> ",date_input.input_value())
    expect(date_input).to_have_value("12/16/2026")
    page.wait_for_timeout(3000)