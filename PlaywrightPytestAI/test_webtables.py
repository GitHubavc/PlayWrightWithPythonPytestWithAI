from playwright.sync_api import Page, expect


DEMO_URL = "https://testautomationpractice.blogspot.com/"


def test_static_web_table(page: Page) -> None:
    page.goto(DEMO_URL, wait_until="domcontentloaded")

    # Locate a table by its name attribute and assert visibility and row count.
    books = page.locator("table[name='BookTable']")
    expect(books).to_be_visible()
    expect(books).to_have_count(1)
    expect(books.locator("tr")).to_have_count(7)  # Header plus six book rows.

    # Assert header content with a role locator.
    headers = books.get_by_role("columnheader")
    expect(headers).to_have_count(4)
    expect(headers).to_have_text(["BookName", "Author", "Subject", "Price"])

    # Find a row by its contents, then assert individual cells with nth().
    java_book = books.get_by_role("row").filter(has_text="Learn Java")
    expect(java_book).to_have_count(1)
    expect(java_book).to_contain_text("Mukesh")
    expect(java_book.locator("td").nth(0)).to_have_text("Learn Java")
    expect(java_book.locator("td").nth(1)).to_have_text("Mukesh")
    expect(java_book.locator("td").nth(2)).to_have_text("Java")
    expect(java_book.locator("td").nth(3)).to_have_text("500")

    # CSS selectors can also target table rows and cells directly.
    expect(books.locator("tr").nth(1).locator("td").nth(0)).to_have_text(
        "Learn Selenium"
    )
    page.wait_for_timeout(5000)


def test_paginated_web_table(page: Page) -> None:
    page.goto(DEMO_URL, wait_until="domcontentloaded")

    products = page.locator("#productTable")
    rows = products.locator("tbody tr")
    pagination = page.locator("#pagination")

    # The demo renders five product rows per page.
    expect(products).to_be_visible()
    expect(products.get_by_role("columnheader")).to_have_text(
        ["ID", "Name", "Price", "Select"]
    )
    expect(rows).to_have_count(5)
    expect(rows.first).to_contain_text("Smartphone")
    expect(rows.last).to_contain_text("Wireless Earbuds")

    # Filter a row by text and check the checkbox in that row.
    earbuds_row = rows.filter(has_text="Wireless Earbuds")
    expect(earbuds_row).to_have_count(1)
    select_checkbox = earbuds_row.get_by_role("checkbox")
    expect(select_checkbox).to_be_visible()
    select_checkbox.check()
    expect(select_checkbox).to_be_checked()

    # Click the second page and assert that the table contents update.
    second_page = pagination.get_by_role("link", name="2", exact=True)
    second_page.click()
    expect(second_page).to_have_class("active")
    expect(rows).to_have_count(5)
    expect(rows.first).to_contain_text("Bluetooth Speaker")
    expect(rows.last).to_contain_text("Digital Camera")
    expect(rows.filter(has_text="Smartphone")).to_have_count(0)
    page.wait_for_timeout(5000)
