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

def select_checkin_date(page:Page,year,month,day):
    while True:
        checkin_month_year = page.locator("h3[aria-live='polite']").nth(0).inner_text()
        current_month,current_year = checkin_month_year.split(" ")
        if current_month == month and current_year == year:
            break
        else:
            page.locator("button[aria-label='Next month']").click() # go to the next month

    all_dates = page.locator("table.b8fcb0c66a tbody").nth(0).locator('td').all()
    for date in all_dates:
        if date.inner_text() == day:
            date.click()
            break

def select_checkout_date(page:Page,year,month,day):
    while True:
        checkout_month_year = page.locator("h3[aria-live='polite']").nth(0).inner_text()
        current_month,current_year = checkout_month_year.split(" ")
        if current_month == month and current_year == year:
            break
        else:
            page.locator("button[aria-label='Next month']").click() # go to the next month

    all_dates = page.locator("table.b8fcb0c66a tbody").nth(1).locator('td').all()
    for date in all_dates:
        if date.inner_text() == day:
            date.click()
            break


def test_bootstrap_date_picker(page:Page):
    page.goto("https://www.booking.com/")
    page.get_by_test_id("searchbox-dates-container").click() # clicked on the date picker
    select_checkin_date(page,"2026","December","28")
    page.wait_for_timeout(3000)
    select_checkout_date(page,"2027","January","03")
    page.wait_for_timeout(3000)

    checkin_text = page.locator("span[data-testid='date-display-field-start']").inner_text()
    checkout_text = page.locator("span[data-testid='date-display-field-end']").inner_text()

    print("Checkin date =====> ",checkin_text," and Checkout date =====> ",checkout_text)
    expect(page.locator("span[data-testid='date-display-field-start']")).to_contain_text(checkin_text)
    expect(page.locator("span[data-testid='date-display-field-end']")).to_contain_text(checkout_text)
