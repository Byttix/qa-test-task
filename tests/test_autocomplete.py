from playwright.sync_api import Page, expect

BASE_URL = "https://practice.expandtesting.com/autocomplete"


def test_autocomplete_shows_suggestions_for_country_search(page: Page):
    """При вводе букв появляется выпадающий список с подсказками"""

    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.locator("#country").fill("ca")

    suggestions = page.locator("#countryautocomplete-list")
    expect(suggestions).to_be_visible()

    expect(suggestions.get_by_text("Canada")).to_be_visible()


def test_autocomplete_selection_fills_input_field(page: Page):

    """Выбор варианта из списка подставляет страну в поле ввода"""
    page.goto(BASE_URL, wait_until="domcontentloaded")

    country_input = page.locator("#country")

    country_input.fill("ca")

    page.locator("#countryautocomplete-list").get_by_text("Canada").click()

    expect(country_input).to_have_value("Canada")