import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page():
    # Этот код выполняется ПЕРЕД каждым тестом
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        yield page  # <--- Тут тест получает готовую страницу и начинает работу
        
        # Этот код выполняется ПОСЛЕ теста
        browser.close()


