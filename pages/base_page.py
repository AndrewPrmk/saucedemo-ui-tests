from selenium.webdriver.remote.webdriver import WebDriver

class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def get_current_url(self):
        return self.driver.current_url

    def open(self, url: str):
        """Открывает указанный URL в браузере"""
        self.driver.get(url)

    def find_element(self, locator: tuple):
        """Находит элемент на странице по его локатору (например, (By.ID, 'user-name'))"""
        return self.driver.find_element(*locator)

    def click(self, locator: tuple):
        """Кликает по найденному элементу"""
        self.find_element(locator).click()

    def type_text(self, locator: tuple, text: str):
        """Очищает поле ввода и вводит текст"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)