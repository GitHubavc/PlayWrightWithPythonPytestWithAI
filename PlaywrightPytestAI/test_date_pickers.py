import re
from datetime import datetime

from playwright.sync_api import Page, expect


DEMO_URL = "https://testautomationpractice.blogspot.com/"


def test_calendar_datepicker_with_month_navigation(page: Page) -> None:
    page.goto(DEMO_URL, wait_until="domcontentloaded")

    date_input = page.locator("#datepicker")
    expect(date_input).to_be_visible()
    date_input.click()

    calendar = page.locator("#ui-datepicker-div")
    expect(calendar).to_be_visible()
    current_month = datetime.strptime(
        calendar.locator(".ui-datepicker-title").inner_text(), "%B %Y"
    )

    # Navigate to the next month and select its 15th day.
    calendar.locator(".ui-datepicker-next").click()
    next_month = (
        1 if current_month.month == 12 else current_month.month + 1
    )
    next_year = current_month.year + (current_month.month == 12)
    expected_date = datetime(next_year, next_month, 15)

    calendar.locator("td[data-handler='selectDay'] a").get_by_text(
        "15", exact=True
    ).click()

    expect(date_input).to_have_value(expected_date.strftime("%m/%d/%Y"))
    expect(calendar).to_be_hidden()


def test_readonly_calendar_datepicker(page: Page) -> None:
    page.goto(DEMO_URL, wait_until="domcontentloaded")

    date_input = page.locator("#txtDate")
    expect(date_input).to_be_visible()
    expect(date_input).to_have_attribute("readonly", "readonly")
    date_input.click()

    calendar = page.locator("#ui-datepicker-div")
    expect(calendar).to_be_visible()
    displayed_month = int(calendar.locator(".ui-datepicker-month").input_value())
    displayed_year = int(calendar.locator(".ui-datepicker-year").input_value())

    # Select a date using the calendar because the input is read-only.
    calendar.locator("td[data-handler='selectDay'] a").get_by_text(
        "15", exact=True
    ).click()

    expect(date_input).to_have_value(re.compile(r"^\d{2}/\d{2}/\d{4}$"))
    selected_date = datetime.strptime(date_input.input_value(), "%d/%m/%Y")
    assert selected_date.day == 15
    assert selected_date.month == displayed_month + 1
    assert selected_date.year == displayed_year
    expect(calendar).to_be_hidden()


def test_native_date_input(page: Page) -> None:
    page.goto(DEMO_URL, wait_until="domcontentloaded")

    native_date = page.locator("input#start-date")
    expect(native_date).to_be_visible()
    expect(native_date).to_have_attribute("type", "date")

    # Native HTML date inputs use the ISO YYYY-MM-DD value format.
    native_date.fill("2026-03-15")
    expect(native_date).to_have_value("2026-03-15")

    native_date.fill("")
    expect(native_date).to_be_empty()


def test_date_range_success_and_validation(page: Page) -> None:
    page.goto(DEMO_URL, wait_until="domcontentloaded")

    start_date = page.locator("#start-date")
    end_date = page.locator("#end-date")
    submit = page.locator(".date-picker-box .submit-btn")
    result = page.locator("#result")

    expect(start_date).to_have_attribute("type", "date")
    expect(end_date).to_have_attribute("type", "date")

    # Valid range: the demo reports the number of days between the dates.
    start_date.fill("2026-03-10")
    end_date.fill("2026-03-15")
    submit.click()
    expect(result).to_have_text("You selected a range of 5 days.")

    # Invalid range: the end date is earlier than the start date.
    start_date.fill("2026-03-15")
    end_date.fill("2026-03-10")
    submit.click()
    expect(result).to_have_text("End date must be after start date.")

    # Empty range: both fields are required by the demo validation.
    start_date.fill("")
    end_date.fill("")
    submit.click()
    expect(result).to_have_text("Please select both start and end dates.")
