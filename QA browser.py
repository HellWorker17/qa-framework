from playwright.sync_api import sync_playwright

def run_test():
    # Запускаем Playwright
    with sync_playwright() as p:
        # Включаем браузер (headless=False означает, что мы увидим окно браузера)
        browser = p.chromium.launch(headless=False)
        
        # Создаем новую вкладку
        page = browser.new_page()
        
        print("Открываю Яндекс...")
        # Идем на сайт
        page.goto("https://ya.ru")
        
        # Получаем заголовок страницы
        title = page.title()
        print(f"✅ Успешно открыт сайт! Заголовок страницы: {title}")
        
        # Оставляем браузер открытым на 3 секунды, чтобы ты успел увидеть
        page.wait_for_timeout(3000)
        
        # Закрываем браузер
        browser.close()

# Запускаем функцию
