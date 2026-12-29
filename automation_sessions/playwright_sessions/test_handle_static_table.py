from playwright.sync_api import Page,expect

def test_handle_static_table(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    table = page.locator("table[name='BookTable'] tbody")
    expect(table).to_be_visible()

    # 1. count total number of rows in the table
    rows = table.locator("tr") # equivalent to page.locator("table[name='BookTable'] tbody tr")
    expect(rows).to_have_count(7)
    row_count = rows.count()
    print("Number of rows in the table: ",row_count)

    # 2. Count total number of columns/headers in the table
    columns = rows.locator("th") # equivalent to page.locator("table[name='BookTable'] tbody tr th")
    expect(columns).to_have_count(4)
    column_count = columns.count()
    print("Number of columns in the table: ",column_count)

    # 3. Read all the data from the second row of the table
    second_row_cells = rows.nth(2).locator("td")
    second_row_texts = second_row_cells.all_inner_texts()
    print("Second row data =====> ",second_row_texts)
    expect(second_row_cells).to_have_text(['Learn Java', 'Mukesh', 'Java', '500'])
    print("Printing second row data.....")
    for text in second_row_texts:
        print(text)

    # 4. Read all the data from the table excluding the header
    all_row_data = rows.all()
    print("Printing all row data.....")
    for row in all_row_data[1:]:
        cols = row.locator("td").all_inner_texts()
        print(cols)

    # 5. Printing author names where author name is 'Mukesh'
    print("Printing book names written by Mukesh.....")
    for row in all_row_data[1:]:
        author_name = row.locator("td").nth(1).inner_text()
        # print(author_name)
        if author_name == "Mukesh":
           book_name = row.locator("td").nth(0).inner_text()
           print(f"{author_name}\t{book_name}")

    # 6. Calculate total price of all the books
    print("Printing data from all the rows and columns...")
    total_price = 0
    for row in all_row_data[1:]:
        price = row.locator("td").nth(3).inner_text()
        total_price = total_price + int(price)
    print("total price = ",total_price)
