from playwright.sync_api import Page, expect


PRACTICE_FORM_URL = "https://testautomationpractice.blogspot.com/"


def test_autosuggest_dropdown(page: Page) -> None:
    page.goto("https://jqueryui.com/autocomplete/", wait_until="domcontentloaded")

    demo = page.frame_locator("iframe.demo-frame")
    tags_input = demo.locator("#tags")
    tags_input.fill("ja")

    suggestions = demo.locator("ul.ui-autocomplete")
    java_suggestion = suggestions.get_by_text("Java", exact=True)
    expect(java_suggestion).to_be_visible()
    java_suggestion.click()

    expect(tags_input).to_have_value("Java")
    expect(suggestions).to_be_hidden()
    page.wait_for_timeout(5000)


def test_bootstrap_dropdown(page: Page) -> None:
    page.goto(
        "https://getbootstrap.com/docs/5.3/components/dropdowns/",
        wait_until="domcontentloaded",
    )

    dropdown_button = page.locator(".bd-example").get_by_role(
        "button", name="Dropdown button", exact=True
    ).first
    dropdown_menu = dropdown_button.locator("xpath=..").locator(".dropdown-menu")

    expect(dropdown_button).to_have_attribute("aria-expanded", "false")
    expect(dropdown_menu).to_be_hidden()

    dropdown_button.click()
    expect(dropdown_button).to_have_attribute("aria-expanded", "true")
    expect(dropdown_menu).to_be_visible()

    dropdown_menu.get_by_role("link", name="Action", exact=True).click()
    expect(dropdown_button).to_have_attribute("aria-expanded", "false")
    expect(dropdown_menu).to_be_hidden()
    page.wait_for_timeout(5000)


def test_native_single_select_dropdown(page: Page) -> None:
    page.goto(PRACTICE_FORM_URL, wait_until="domcontentloaded")

    country = page.get_by_label("Country:")
    expect(country).to_be_visible()
    expect(country).to_have_value("usa")

    # Native <select>: select by option value and assert the selected value.
    country.select_option("canada")
    expect(country).to_have_value("canada")
    expect(country.locator("option:checked")).to_have_text("Canada")
    page.wait_for_timeout(5000)


def test_native_multiselect_dropdown(page: Page) -> None:
    page.goto(PRACTICE_FORM_URL, wait_until="domcontentloaded")

    colors = page.locator("select#colors")
    expect(colors).to_be_visible()
    expect(colors).to_have_attribute("multiple", "")

    # Native multi-select: pass a list of option values to select_option.
    colors.select_option(["blue", "yellow", "white"])
    expect(colors).to_have_values(["blue", "yellow", "white"])
    page.wait_for_timeout(5000)


def test_hidden_hover_dropdown(page: Page) -> None:
    page.goto(PRACTICE_FORM_URL, wait_until="domcontentloaded")

    dropdown_button = page.get_by_role("button", name="Point Me", exact=True)
    dropdown_menu = page.locator(".dropdown-content")
    mobile_link = dropdown_menu.get_by_role("link", name="Mobiles", exact=True)

    # This CSS menu is hidden until its trigger is hovered.
    expect(dropdown_menu).to_be_hidden()
    dropdown_button.hover()
    expect(dropdown_menu).to_be_visible()
    expect(mobile_link).to_be_visible()
    page.wait_for_timeout(5000)
