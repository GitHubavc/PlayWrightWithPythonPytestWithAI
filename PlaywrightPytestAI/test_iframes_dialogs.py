from playwright.sync_api import Dialog, Page, expect


DEMO_URL = "https://the-internet.herokuapp.com"


def test_edit_content_inside_iframe(page: Page) -> None:
    page.goto(f"{DEMO_URL}/iframe", wait_until="domcontentloaded")

    editor_frame = page.frame_locator("iframe#mce_0_ifr")
    editor = editor_frame.locator("body#tinymce")

    expect(editor).to_be_visible()
    expect(editor).to_have_attribute("contenteditable", "true")
    editor.fill("Text entered inside the iframe")
    expect(editor).to_have_text("Text entered inside the iframe")


def test_accept_javascript_alert(page: Page) -> None:
    page.goto(f"{DEMO_URL}/javascript_alerts", wait_until="domcontentloaded")
    dialog_details: list[tuple[str, str | None]] = []

    def accept_alert(dialog: Dialog) -> None:
        dialog_details.append((dialog.type, dialog.message))
        dialog.accept()

    page.once("dialog", accept_alert)
    page.get_by_role("button", name="Click for JS Alert").click()

    assert dialog_details == [("alert", "I am a JS Alert")]
    expect(page.locator("#result")).to_have_text("You successfully clicked an alert")


def test_accept_javascript_confirm(page: Page) -> None:
    page.goto(f"{DEMO_URL}/javascript_alerts", wait_until="domcontentloaded")
    dialog_details: list[tuple[str, str | None]] = []

    def accept_confirm(dialog: Dialog) -> None:
        dialog_details.append((dialog.type, dialog.message))
        dialog.accept()

    page.once("dialog", accept_confirm)
    page.get_by_role("button", name="Click for JS Confirm").click()

    assert dialog_details == [("confirm", "I am a JS Confirm")]
    expect(page.locator("#result")).to_have_text("You clicked: Ok")


def test_dismiss_javascript_confirm(page: Page) -> None:
    page.goto(f"{DEMO_URL}/javascript_alerts", wait_until="domcontentloaded")
    dialog_details: list[tuple[str, str | None]] = []

    def dismiss_confirm(dialog: Dialog) -> None:
        dialog_details.append((dialog.type, dialog.message))
        dialog.dismiss()

    page.once("dialog", dismiss_confirm)
    page.get_by_role("button", name="Click for JS Confirm").click()

    assert dialog_details == [("confirm", "I am a JS Confirm")]
    expect(page.locator("#result")).to_have_text("You clicked: Cancel")


def test_accept_javascript_prompt_with_input(page: Page) -> None:
    page.goto(f"{DEMO_URL}/javascript_alerts", wait_until="domcontentloaded")
    dialog_details: list[tuple[str, str | None, str]] = []

    def enter_prompt_text(dialog: Dialog) -> None:
        dialog_details.append((dialog.type, dialog.message, dialog.default_value))
        dialog.accept("Playwright demo")

    page.once("dialog", enter_prompt_text)
    page.get_by_role("button", name="Click for JS Prompt").click()

    assert dialog_details == [("prompt", "I am a JS prompt", "")]
    expect(page.locator("#result")).to_have_text("You entered: Playwright demo")


def test_dismiss_javascript_prompt(page: Page) -> None:
    page.goto(f"{DEMO_URL}/javascript_alerts", wait_until="domcontentloaded")
    dialog_details: list[tuple[str, str | None]] = []

    def dismiss_prompt(dialog: Dialog) -> None:
        dialog_details.append((dialog.type, dialog.message))
        dialog.dismiss()

    page.once("dialog", dismiss_prompt)
    page.get_by_role("button", name="Click for JS Prompt").click()

    assert dialog_details == [("prompt", "I am a JS prompt")]
    expect(page.locator("#result")).to_have_text("You entered: null")
