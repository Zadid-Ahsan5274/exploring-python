import time
from playwright.sync_api import Page, expect

def test_handle_bootstrap_dropdown(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # Login Steps
    page.fill("input[name='username']","Admin")
    page.fill("input[name='password']","admin123")
    page.click("button[type='submit']")

    # Click on PIM
    page.get_by_text("PIM").click()

    # Click on the Job title dropdown
    # page.locator("form i").nth(3).click() # this will open options from the dropdown
    page.locator("form i").nth(2).click()
    time.sleep(3)

    # Capture all the options from the dropdown
    options = page.locator("div[role='listbox'] span")

    count = options.count()
    print("Number of dropdown options: ",count)
    expect(options).to_have_count(count) # assertions for counting the options

    # Print all the options of the dropdown
    # print("All the options from the dropdown =====> ",options.all_text_contents())

    # Print all the options text using loop
    for i in range(count):
        print(options.nth(i).text_content())

    # Select click on specific option
    for i in range(count):
        text = options.nth(i).text_content()
        if text == "Finance Manager":
            print("Matching success...")
            options.nth(i).click()
            time.sleep(5)
            break

    selected_value = page.locator(".oxd-input-group").filter(has_text="Job Title") \
                     .locator(".oxd-select-text-input").inner_text()
    time.sleep(3)
    print("Selected dropdown option: ",selected_value)

    page.wait_for_timeout(5000)

def test_comparison_of_methods(page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    products = page.locator(".product-title") # 6 products
    # inner_text() vs text_content()
    print("Using inner text: ",products.nth(1).inner_text()) # return actual text
    print("Using text content: ", products.nth(1).text_content()) # return content with special chars and specs
    count = products.count()
    for i in range(count):
        print("Using inner_text() =====>",products.nth(i).inner_text())
        # print("Using text_content() =====>", products.nth(i).text_content())
        product_name = products.nth(i).text_content()
        print("Product name: ",product_name)

    # all_inner_texts() vs all_text_contents()
    product_names = products.all_text_contents()
    # product_names1 = products.all_inner_texts()
    print(product_names)
    # print(product_names1)
    product_names_trimmed = [text.strip() for text in product_names]
    print(product_names_trimmed)

    # all()
    product_locators = products.all()
    print(product_locators[0].inner_text())

    for product_locator in product_locators:
        print(product_locator.inner_text())

    for i in range(len(product_locators)):
        print(product_locators[i].inner_text())
