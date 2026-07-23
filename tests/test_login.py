from pages.login_page import LoginPage

# Позитивный тест: успешный вход с валидными данными
def test_successful_login(driver):
    login_page: LoginPage = LoginPage(driver)
    login_page.open_page()

    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in login_page.get_current_url(), \
        f"Ожидался переход на страницу каталога, но текущий URL: {login_page.get_current_url()}"

# Негативный тест: проверка ошибки при вводе неверного пароля
def test_login_with_invalid_password(driver):
    login_page = LoginPage(driver)
    login_page.open_page()

    login_page.login("standard_user", "invalid_password")

    expected_error = "Epic sadface: Username and password do not match any user in this service"
    actual_error = login_page.get_error_message()

    assert actual_error == expected_error, \
        f"Текст ошибки не совпал!\nОжидалось: '{expected_error}'\nПолучено: '{actual_error}'"

# Негативный тест: попытка входа заблокированным пользователем
def test_login_locked_out_user(driver):
    login_page = LoginPage(driver)
    login_page.open_page()

    login_page.login("locked_out_user", "secret_sauce")

    expected_error = "Epic sadface: Sorry, this user has been locked out."
    actual_error = login_page.get_error_message()

    assert expected_error == actual_error, \
        f"Текст ошибки заблокированного пользователя не совпал!\nПолучено: '{actual_error}'"