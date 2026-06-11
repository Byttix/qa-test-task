from playwright.sync_api import Page, expect

BASE_URL = "https://practice.expandtesting.com/inputs"


def test_display_inputs_shows_entered_values(page: Page):
    """Заполнение полей и проверка отображения в блоке Output"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.get_by_label("Input: Number").fill("42")
    page.get_by_label("Input: Text").fill("Hello World")
    page.get_by_label("Input: Password").fill("MySecret123")
    page.get_by_label("Input: Date").fill("2026-06-12")

    page.get_by_role("button", name="Display Inputs").click()

    expect(page.locator("#output-number")).to_have_text("42")
    expect(page.locator("#output-text")).to_have_text("Hello World")
    expect(page.locator("#output-password")).to_have_text("MySecret123")
    expect(page.locator("#output-date")).to_have_text("2026-06-12")


def test_clear_inputs_resets_all_fields(page: Page):
    """Кнопка Clear Inputs очищает все поля формы"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.get_by_label("Input: Number").fill("99")
    page.get_by_label("Input: Text").fill("Test")
    page.get_by_label("Input: Password").fill("Password123")
    page.get_by_label("Input: Date").fill("2026-06-01")

    page.get_by_role("button", name="Clear Inputs").click()

    expect(page.get_by_label("Input: Number")).to_have_value("")
    expect(page.get_by_label("Input: Text")).to_have_value("")
    expect(page.get_by_label("Input: Password")).to_have_value("")
    expect(page.get_by_label("Input: Date")).to_have_value("")