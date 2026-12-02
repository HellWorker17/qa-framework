import pytest
from playwright.sync_api import sync_playwright

def test_successful_login():
    """Проверка успешного входа в систему (Позитивный тест)"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        page.goto("https://www.saucedemo.com/")
        
        # Вводим правильные данные
        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()
        
        # Ждем загрузки страницы
        page.wait_for_timeout(2000)
        
        # ПРОВЕРКА (Assert): Утверждаем, что заголовок страницы равен "Products"
        # Если это не так, Pytest выдаст ошибку и закрасит тест красным
        assert page.locator(".title").inner_text() == "Products"
        
        browser.close()

def test_failed_login():
    """Проверка ошибки при неверном пароле (Негативный тест)"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        page.goto("https://www.saucedemo.com/")
        
        # Вводим НЕПРАВИЛЬНЫЙ пароль
        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("wrong_password")
        page.locator("#login-button").click()
        
        page.wait_for_timeout(1000)
        
        # ПРОВЕРКА: Утверждаем, что появился блок с текстом ошибки
        error_text = page.locator("h3[data-test='error']").inner_text()
        assert "Username and password do not match" in error_text
        
        browser.close()
        