import re

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, expect


def go_to_page(page: Page, url: str) -> None:
    response = page.goto(url, wait_until="domcontentloaded")
    assert response is not None and response.ok, f"Could not load {url}"


def verify_page_title(page: Page, expected_title: str | re.Pattern[str]) -> None:
    expect(page).to_have_title(expected_title)


def test_google_homepage(page: Page) -> None:
    go_to_page(page, "https://www.google.com/")

    # Dismiss Google's optional consent prompt without accepting additional cookies.
    reject_button = page.get_by_role(
        "button", name=re.compile("Reject all", re.IGNORECASE)
    )
    try:
        reject_button.wait_for(state="visible", timeout=10000)
    except PlaywrightTimeoutError:
        pass
    else:
        reject_button.click()

    search_box = page.get_by_role("combobox", name="Search")
    expect(search_box).to_be_visible(timeout=10000)
    logo = page.get_by_role("img", name="Google")

    verify_page_title(page, "Google")
    verify_page_title(page, re.compile(r"Google"))
    expect(page).to_have_url(re.compile(r"^https://www\.google\.com/"))

    expect(page.locator("body")).to_be_attached()
    expect(page.locator("body")).to_be_visible()
    expect(page.get_by_role("search")).to_be_visible()
    expect(page.get_by_role("search")).to_have_count(1)

    expect(logo).to_be_attached()
    expect(logo).to_be_visible()
    expect(logo).to_have_count(1)
    expect(logo).to_have_accessible_name("Google")

    expect(search_box).to_be_attached()
    expect(search_box).to_be_visible()
    expect(search_box).to_be_enabled()
    expect(search_box).to_be_editable()
    expect(search_box).to_be_empty()
    expect(search_box).to_have_count(1)
    expect(search_box).to_have_attribute("name", "q")
    expect(search_box).to_have_accessible_name("Search")

    expect(page.get_by_role("button", name="I'm Feeling Lucky")).to_be_visible()
    expect(page.get_by_role("button", name="Search by voice")).to_be_visible()
    expect(page.get_by_role("button", name="Search by image")).to_be_visible()

    expect(page.get_by_role("link", name="Gmail")).to_be_visible()
    expect(page.get_by_role("link", name="About")).to_be_visible()
