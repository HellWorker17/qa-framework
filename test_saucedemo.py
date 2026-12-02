from login_page import LoginPage

def test_successful_login(page):
    login_page = LoginPage(page) # Подключаем нашу страницу
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    
    page.wait_for_timeout(2000)
    assert page.locator(".title").inner_text() == "WrongText"

def test_failed_login(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "wrong_password")
    
    page.wait_for_timeout(1000)
    assert "Username and password do not match" in login_page.get_error_text()