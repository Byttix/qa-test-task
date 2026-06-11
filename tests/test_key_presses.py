import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://practice.expandtesting.com/key-presses"

@pytest.mark.parametrize("key_name, expected_text", [
    ("Escape", "ESCAPE"),
    ("Control", "CONTROL"),
    ("Enter", "ENTER"),
    ("Backspace", "BACK_SPACE"),
    ("Tab", "TAB"),
    ("Shift", "SHIFT"),
    ("Alt", "ALT"),
])
def test_key_press_shows_correct_result(page: Page, key_name: str, expected_text: str):
    """Проверка отображения нажатой клавиши в блоке Result"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.keyboard.press(key_name)

    expect(page.locator("#result")).to_contain_text(f"You entered: {expected_text}")