import re

from playwright.sync_api import Page, expect


def test_css_locators(page: Page) -> None:
    page.goto(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login",
        wait_until="domcontentloaded",
    )

    username = page.locator("input[name='username']")
    password = page.locator("input[name='password']")
    login_button = page.locator("button[type='submit']")

    expect(username).to_be_visible()
    expect(password).to_be_visible()
    expect(login_button).to_be_visible()

    username.fill("Admin")
    password.fill("admin123")
    login_button.click()

    expect(page).to_have_url(
        re.compile(r"/dashboard/index$"),
        timeout=10000,
    )
