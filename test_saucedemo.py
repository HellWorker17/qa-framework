def test_successful_login(page):
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()
    
    page.wait_for_timeout(2000)
    assert page.locator(".title").inner_text() == "Products"

def test_failed_login(page):
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("wrong_password")
    page.locator("#login-button").click()
    
    page.wait_for_timeout(1000)
    error_text = page.locator("h3[data-test='error']").inner_text()
    assert "Username and password do not match" in error_text