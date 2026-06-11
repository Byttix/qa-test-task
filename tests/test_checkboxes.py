from playwright.sync_api import Page, expect

BASE_URL = "https://practice.expandtesting.com/checkboxes"


def test_activate_checkbox(page: Page):
    """Активация чекбокса, который изначально не отмечен"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    checkbox = page.get_by_role("checkbox", name="Checkbox 1")

    expect(checkbox).not_to_be_checked()

    checkbox.check()

    expect(checkbox).to_be_checked()


def test_deactivate_checkbox(page: Page):
    """Деактивация чекбокса, который изначально отмечен."""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    checkbox = page.get_by_role("checkbox", name="Checkbox 2")

    expect(checkbox).to_be_checked()

    checkbox.uncheck()

    expect(checkbox).not_to_be_checked()


def test_toggle_multiple_checkboxes(page: Page):
    """Переключение состояния нескольких чекбоксов"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    first = page.get_by_role("checkbox", name="Checkbox 1")
    second = page.get_by_role("checkbox", name="Checkbox 2")

    first.click()
    second.click()

    expect(first).to_be_checked()
    expect(second).not_to_be_checked()


def test_checkbox_state_does_not_persist_after_reload(page: Page):
    """Состояние чекбокса не сохраняется после перезагрузки страницы"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    checkbox = page.get_by_role("checkbox", name="Checkbox 1")

    checkbox.check()
    expect(checkbox).to_be_checked()

    page.reload(wait_until="domcontentloaded")

    # После reload состояние должно сброситься
    expect(checkbox).not_to_be_checked()