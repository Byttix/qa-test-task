from playwright.sync_api import Page, expect

BASE_URL = "https://practice.expandtesting.com/login"

def test_successful_login_with_valid_credentials(page: Page):
    """Позитивный сценарий: успешный вход с валидными кредами"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.locator("#username").fill("practice")

    page.locator("#password").fill("SuperSecretPassword!")

    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url("https://practice.expandtesting.com/secure")

    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")


def test_login_with_invalid_username(page: Page):
    """Негативный сценарий: невалидный логин, валидный пароль."""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.locator("#username").fill("invalid_user")
    page.locator("#password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url("https://practice.expandtesting.com/login")
    expect(page.locator("#flash")).to_contain_text("Your username is invalid!")


def test_login_with_invalid_password(page: Page):
    """Негативный сценарий: валидный логин, невалидный пароль"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.locator("#username").fill("practice")
    page.locator("#password").fill("wrong_password")
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url("https://practice.expandtesting.com/login")
    expect(page.locator("#flash")).to_contain_text("Your password is invalid!")


def test_login_with_empty_fields(page: Page):
    """Негативный сценарий: пустые поля логина и пароля"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url("https://practice.expandtesting.com/login")
    expect(page.locator("#flash")).to_contain_text("Your username is invalid!")