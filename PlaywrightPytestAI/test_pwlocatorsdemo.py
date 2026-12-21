from os import wait

from playwright.sync_api import Page, expect


def test_verify_pwlocators(page: Page) :
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    UserNameText = page.get_by_text("Username : Admin")
    expect(UserNameText).to_be_visible()
    PasswordText = page.get_by_text("Password : admin123")
    expect(PasswordText).to_be_visible()
    LoginButton=page.get_by_role("button",name="Login")
    expect(LoginButton).to_be_visible()

    page.get_by_role("textbox", name="username").fill("Admin")
    page.get_by_role("textbox", name="password").fill("admin123")
    LoginButton.click()
    page.wait_for_timeout(2000)




