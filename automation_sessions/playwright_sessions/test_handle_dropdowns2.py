from playwright.sync_api import Page, expect

def test_single_select_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # 3 ways to select option from the dropdown
    # page.locator("#country").select_option("Brazil") # by label
    # page.locator("#country").select_option(label="Brazil") # by label

    # page.locator("#country").select_option("china") # by value
    # page.locator("#country").select_option(value="china")  # by value

    page.locator("#country").select_option(index=3)  # by index -> index starts from 0

    # Check number of options of the dropdown
    dropdown_options = page.locator("#country option")
    expect(dropdown_options).to_have_count(10)
    options_texts = [text.strip() for text in dropdown_options.all_text_contents()]
    print(options_texts)

    # print options using loop
    for option in options_texts:
        print(f"{option},",end=" ")
    print()

    page.wait_for_timeout(3000)

def test_multiple_select_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # Select multiple options from the dropdown -  3 ways
    # page.locator("#colors").select_option(["Red","Green","Blue"])  # by label
    # page.locator("#colors").select_option(label=["Red", "Green", "Blue"]) # by label

    # page.locator("#colors").select_option(value=["Yellow", "Green", "White"])  # by value
    # page.locator("#colors").select_option(index=[2,5,6]) # by index

    # dropdown_options = page.locator("#colors option") # unsorted list
    dropdown_options = page.locator("#animals option")  # sorted list
    expect(dropdown_options).to_have_count(10)

    options_text = [text.strip() for text in dropdown_options.all_text_contents()]
    original_list = options_text.copy()
    sorted_list = sorted(original_list) # sorted_list = sorted(original_list,reverse=True)

    print("original list: ",original_list)
    print("sorted list: ",sorted_list)

    if original_list == sorted_list:
        print("dropdown options are sorted order...")
        assert True
    else:
        print("dropdown options are not sorted order...")
        assert False

    page.wait_for_timeout(3000)

def test_dropdown_handle_assignment(page:Page):
    page.goto("https://bstackdemo.com/")
    dropdown_list = page.locator("//div[@class='sort']//select")
    dropdown_list.select_option(value="lowestprice")
    page.wait_for_timeout(3000)
    product_names = page.locator(".shelf-item__title").all_inner_texts()
    product_prices = page.locator(".shelf-item__price .val").all_inner_texts()

    for name,price in zip(product_names,product_prices):
        print(f"{name}, and it's price is {price.strip()}")

    page.wait_for_timeout(3000)