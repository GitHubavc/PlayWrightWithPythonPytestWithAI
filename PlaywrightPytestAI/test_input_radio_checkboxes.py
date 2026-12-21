from playwright.sync_api import Page, expect


def test_inputs_radio_buttons_and_checkboxes(page: Page) -> None:
    page.goto(
        "https://testautomationpractice.blogspot.com/",
        wait_until="domcontentloaded",
    )

    # Locate text inputs by their placeholders and verify the entered values.
    name_input = page.get_by_placeholder("Enter Name")
    email_input = page.get_by_placeholder("Enter EMail")
    phone_input = page.get_by_placeholder("Enter Phone")

    name_input.fill("Taylor Example")
    email_input.fill("taylor@example.com")
    phone_input.fill("5551234567")

    expect(name_input).to_have_value("Taylor Example")
    expect(email_input).to_have_value("taylor@example.com")
    expect(phone_input).to_have_value("5551234567")

    # Locate a textarea with a CSS selector and assert its value.
    address = page.locator("textarea#textarea")
    address.fill("123 Example Street")
    expect(address).to_have_value("123 Example Street")

    # Use the accessible radio name, then CSS to choose the other radio.
    male_radio = page.get_by_role("radio", name="Male", exact=True)
    male_radio.check()
    expect(male_radio).to_be_checked()

    female_radio = page.locator("input#female")
    female_radio.check()
    expect(female_radio).to_be_checked()
    expect(male_radio).not_to_be_checked()

    # Check options by associated label and by CSS selector.
    sunday_checkbox = page.get_by_label("Sunday")
    sunday_checkbox.check()
    expect(sunday_checkbox).to_be_checked()

    monday_checkbox = page.locator("input#monday")
    monday_checkbox.check()
    expect(monday_checkbox).to_be_checked()
