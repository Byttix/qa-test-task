import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://practice.expandtesting.com/forgot-password"
SUCCESS_MESSAGE = "An e-mail has been sent to you which explains how to reset your password."


@pytest.mark.parametrize("invalid_email", [
    "",
    "notanemail",
    "test@",
    "@example.com",
])
def test_invalid_email_does_not_submit(page: Page, invalid_email: str):
    """Невалидный email не позволяет отправить форму (HTML5 validation блокирует)"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.locator("#email").fill(invalid_email)
    page.get_by_role("button", name="Retrieve password").click()

    expect(page.get_by_text(SUCCESS_MESSAGE)).not_to_be_visible()


def test_valid_email_submits_successfully(page: Page):
    """Валидный email успешно отправляет форму, появляется сообщение об успехе"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.locator("#email").fill("test@example.com")
    page.get_by_role("button", name="Retrieve password").click()

    expect(page.get_by_text(SUCCESS_MESSAGE)).to_be_visible()