import re

from playwright.sync_api import Page, expect


DEMO_URL = "https://testautomationpractice.blogspot.com/"
EXPECTED_PRODUCTS = [
    "Smartphone",
    "Laptop",
    "Tablet",
    "Smartwatch",
    "Wireless Earbuds",
    "Bluetooth Speaker",
    "Television",
    "Action Camera",
    "Gaming Console",
    "Digital Camera",
    "Smart Home Hub",
    "Router",
    "Portable Charger",
    "Fitness Tracker",
    "Desktop Computer",
    "E-Reader",
    "VR Headset",
    "Streaming Device",
    "Soundbar",
    "Wireless Mouse 20",
]


def test_product_table_pagination(page: Page) -> None:
    page.goto(DEMO_URL, wait_until="domcontentloaded")

    table = page.locator("#productTable")
    rows = table.locator("tbody tr")
    page_links = page.locator("#pagination a")

    # Validate that the table, headers, and all page links are present.
    expect(table).to_be_visible()
    expect(table.locator("thead th")).to_have_text(["ID", "Name", "Price", "Select"])
    expect(page_links).to_have_count(4)
    expect(page_links).to_have_text(["1", "2", "3", "4"])

    # The first page is selected initially and shows the first five products.
    expect(page_links.nth(0)).to_have_class(re.compile(r"\bactive\b"))
    expect(rows).to_have_count(5)

    all_product_names: list[str] = []
    for page_number in range(1, 5):
        page_link = page.locator("#pagination a").nth(page_number - 1)
        page_link.click()

        expect(page_link).to_have_class(re.compile(r"\bactive\b"))
        expect(page.locator("#pagination a.active")).to_have_count(1)
        expect(rows).to_have_count(5)

        visible_ids: list[str] = []
        for row in rows.all():
            cells = row.locator("td")
            expect(cells).to_have_count(4)
            cell_values = [cell.inner_text().strip() for cell in cells.all()]

            product_id, name, price, _ = cell_values
            expect(row).to_be_visible()
            assert product_id.isdigit()
            assert name
            assert re.fullmatch(r"\$\d+\.\d{2}", price), (
                f"Unexpected price format for {name}: {price}"
            )

            checkbox = row.locator("input[type='checkbox']")
            expect(checkbox).to_be_visible()
            expect(checkbox).not_to_be_checked()

            visible_ids.append(product_id)
            all_product_names.append(name)

        expected_first_id = str((page_number - 1) * 5 + 1)
        expected_last_id = str(page_number * 5)
        assert visible_ids == [
            str(product_id)
            for product_id in range(int(expected_first_id), int(expected_last_id) + 1)
        ]

    # Confirm pagination exposed every product exactly once and in order.
    assert all_product_names == EXPECTED_PRODUCTS

    # Re-selecting the active page should keep its rows and active state.
    page_two = page.locator("#pagination a").nth(1)
    page_two.click()
    expect(page_two).to_have_class(re.compile(r"\bactive\b"))
    expect(rows.first.locator("td").nth(1)).to_have_text("Bluetooth Speaker")
    expect(rows.last.locator("td").nth(1)).to_have_text("Digital Camera")

    # Page 1 and page 4 remain directly selectable as the first/last boundaries.
    first_page = page.locator("#pagination a").first
    first_page.click()
    expect(first_page).to_have_class(re.compile(r"\bactive\b"))
    expect(rows.first.locator("td").nth(1)).to_have_text("Smartphone")

    last_page = page.locator("#pagination a").last
    last_page.click()
    expect(last_page).to_have_class(re.compile(r"\bactive\b"))
    expect(rows.last.locator("td").nth(1)).to_have_text("Wireless Mouse 20")
