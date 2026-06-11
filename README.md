# QA Test Task — Automated UI Tests

Автоматизированные UI-тесты для (https://practice.expandtesting.com).

## Стек

- **Язык:** Python 3.10+
- **Тест-фреймворк:** Pytest
- **UI-автоматизация:** Playwright
- **Браузер:** Chromium

> **Примечание о выборе стека:** в требованиях вакансии указан JS/TS + Playwright. Тестовое выполнено на Python + Playwright из-за ограниченного времени на знакомство с TypeScript. Готов быстро освоить основной стек команды.

## Что покрыто тестами

| Страница | Тестов | Сценарии |
|---|---|---|
| Login | 4 | Валидный вход, невалидный логин, невалидный пароль, пустые поля 
| Inputs | 2 | Заполнение формы, очистка полей 
| Forgot Password | 5 | Параметризованная валидация email (4 невалидных + 1 валидный) 
| Checkboxes | 4 | Активация, деактивация, переключение нескольких, сохранение состояния после reload 
| Key Presses | 7 | Escape, Control, Enter, Backspace, Tab, Shift, Alt 
| Autocomplete | 2 | Появление подсказок, выбор страны из списка 


**Итого: 24 теста, все проходят.**

## Запуск

### Требования
- Python 3.10+
- Git

### Установка

```bash
# Клонируем репо
git clone git@github.com:Byttix/qa-test-task.git
cd qa-test-task

# Виртуальное окружение
python -m venv venv
source venv/Scripts/activate   # Windows (Git Bash)
# или: source venv/bin/activate  # Linux/Mac

# Зависимости
pip install -r requirements.txt
playwright install
```

### Запуск тестов

```bash
pytest                        # все тесты
pytest tests/test_login.py    # тесты одной страницы
pytest -v                     # с подробным выводом
pytest --headless             # без видимого браузера (быстрее)
```

## Наблюдения по работе сайта

В процессе автоматизации обнаружены несколько особенностей поведения:

- **Клавиша Backspace** возвращается как `BACK_SPACE` (с подчёркиванием) — вероятно, legacy-наименование из старого JavaScript Key API. Современный стандарт — `Backspace`.
- **Date input** хранит значение в ISO-формате `YYYY-MM-DD` независимо от того, как браузер отображает дату пользователю.