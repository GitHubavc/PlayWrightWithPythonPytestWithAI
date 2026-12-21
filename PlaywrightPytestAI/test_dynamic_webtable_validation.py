from playwright.sync_api import Locator, Page, expect


DEMO_URL = "https://testautomationpractice.blogspot.com/"


def _find_process_row(table_rows: Locator, process_name: str) -> Locator:
    for row in table_rows.all():
        if row.locator("td").first.inner_text().strip() == process_name:
            return row

    raise AssertionError(f"Process row not found: {process_name}")


def test_dynamic_webtable_metrics(page: Page) -> None:
    page.goto(DEMO_URL, wait_until="domcontentloaded")

    headers = page.locator("#taskTable thead th")
    rows = page.locator("#taskTable tbody tr")
    expect(headers).to_have_count(5)
    expect(rows).to_have_count(4)

    # Resolve each cell by its header because the metric columns are shuffled.
    column_indexes = {
        header.strip(): index for index, header in enumerate(headers.all_inner_texts())
    }

    metrics = [
        ("CPU load of Chrome process", "Chrome", "CPU (%)", ".chrome-cpu"),
        (
            "Memory Size of Firefox process",
            "Firefox",
            "Memory (MB)",
            ".firefox-memory",
        ),
        (
            "Network speed of Chrome process",
            "Chrome",
            "Network (Mbps)",
            ".chrome-network",
        ),
        (
            "Disk space of Firefox process",
            "Firefox",
            "Disk (MB/s)",
            ".firefox-disk",
        ),
    ]

    for label, process_name, column_name, display_selector in metrics:
        assert column_name in column_indexes, f"Missing table column: {column_name}"

        process_row = _find_process_row(rows, process_name)
        table_value = (
            process_row.locator("td")
            .nth(column_indexes[column_name])
            .inner_text()
            .strip()
        )

        displayed_value = page.locator(f"#displayValues {display_selector}")
        expect(displayed_value).to_be_visible()
        expect(displayed_value).to_have_text(table_value)

        print(f"{label}: {table_value}")
