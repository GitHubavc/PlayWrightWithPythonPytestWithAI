from playwright.sync_api import Page, expect


def test_built_in_locators(page: Page) -> None:
    # Make a tiny page for this lesson, so the examples do not depend on a website.
    page.set_content(
        """
        <h1>My little shop</h1>
        <button>Save</button>
        <p>Fresh apples</p>
        <label for="name">Your name</label>
        <input id="name">
        <input placeholder="Find a fruit">
        <img src="apple.png" alt="A red apple">
        <a title="Read the help page">Help</a>
        <button data-testid="buy-button">Buy</button>
        <div class="message">Order ready</div>
        <section aria-label="Cart">
            <button>Checkout</button>
        </section>
        """
    )

    # 1. Role: find an element by what it does, such as a button or a link.
    save_button = page.get_by_role("button", name="Save")
    expect(save_button).to_be_visible()

    # 2. Text: find an element by the words a person can see on the page.
    apples_text = page.get_by_text("Fresh apples")
    expect(apples_text).to_be_visible()

    # 3. Label: find a form field by the text next to it.
    name_field = page.get_by_label("Your name")
    expect(name_field).to_be_visible()

    # 4. Placeholder: find an empty field by its hint text.
    fruit_search = page.get_by_placeholder("Find a fruit")
    expect(fruit_search).to_be_visible()

    # 5. Alt text: find an image by its description for screen readers.
    apple_picture = page.get_by_alt_text("A red apple")
    expect(apple_picture).to_be_visible()

    # 6. Title: find an element by its title hint, often shown on hover.
    help_link = page.get_by_title("Read the help page")
    expect(help_link).to_be_visible()

    # 7. Test ID: find an element by a stable test-only marker in the HTML.
    buy_button = page.get_by_test_id("buy-button")
    expect(buy_button).to_be_visible()

    # 8. CSS or XPath: locator() also accepts CSS selectors and XPath.
    # CSS is usually easier to read; use it when the other locators do not fit.
    message = page.locator("div.message")
    expect(message).to_have_text("Order ready")
    same_message = page.locator("xpath=//div[@class='message']")
    expect(same_message).to_have_text("Order ready")

    # Locators can be combined: first find the Cart area, then its button.
    checkout = page.get_by_role("region", name="Cart").get_by_role(
        "button", name="Checkout"
    )
    expect(checkout).to_be_visible()
