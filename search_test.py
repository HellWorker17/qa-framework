from playwright.sync_api import sync_playwright

def run_search_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        print("Открываю Википедию...")
        page.goto("https://ru.wikipedia.org")
        
        print("Ввожу слово 'Python' в поиск...")
        # Ищем поле поиска и вводим текст
        page.fill('input[name="search"]', "Python")
        
        print("Нажимаю кнопку 'Найти'...")
        # Нажимаем Enter на клавиатуре
        page.keyboard.press("Enter")
        
        # Ждем загрузки результатов
        page.wait_for_timeout(2000)
        
        print("Проверяю результат...")
        # Получаем заголовок страницы
        page_title = page.title()
        
        # Проверяем, есть ли слово Python в заголовке
        if "Python" in page_title:
            print(f"✅ Тест пройден! Страница содержит 'Python'. Заголовок: {page_title}")
        else:
            print(f"❌ Тест упал! Заголовок не тот: {page_title}")
            
        page.wait_for_timeout(3000)
        browser.close()

run_search_test()