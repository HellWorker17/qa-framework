def register_user(username, password):
    # Проверка длины логина
    if len(username) < 5:
        print(f"❌ {username}: Ошибка! Логин слишком короткий.")
        return

    # Проверка пароля (длина и наличие @)
    if len(password) >= 8 and '@' in password:
        print(f"✅ {username}: Успешная регистрация!")
    else:
        print(f"❌ {username}: Ошибка! Пароль ненадежный (нужно 8+ символов и @).")

# Наши тестовые данные
register_user("admin", "password123")  # Логин 5 символов. Пароль 11 символов, но без @. 
register_user("user1", "pass@word")    # Логин 5 символов. Пароль 9 символов, есть @.
register_user("superadmin", "pass")    # Логин 10 символов. Пароль 4 символа, без @.
register_user("test", "pass@123")      # Логин 4 символа. Пароль 8 символов, есть @.