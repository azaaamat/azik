
import os
import tempfile
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

HTML = """<!DOCTYPE html>
<html lang="ru">
<head><meta charset="UTF-8"><title>Регистрация</title></head>
<body>
<h1>Форма регистрации</h1>
<form id="registrationForm">
    <input type="text" id="firstName" placeholder="Имя" required><br>
    <input type="text" id="lastName" placeholder="Фамилия" required><br>
    <input type="email" id="email" placeholder="Email" required><br>
    <input type="password" id="password" placeholder="Пароль" required><br>
    <button type="submit" id="submitBtn">Зарегистрироваться</button>
</form>
</body>
</html>"""


class RegisterPage:
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.ID, "submitBtn")

    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.url)
        return self

    def fill_form(self, first_name, last_name, email, password):
        self.wait.until(EC.presence_of_element_located(self.FIRST_NAME)).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.EMAIL).send_keys(email)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.SUBMIT).click()
        return self


def test_successful_registration(driver, url):
    page = RegisterPage(driver, url).open()
    email = f"azik{int(time.time())}@example.com"
    page.fill_form("Азик", "Азиков", email, "Azik_5")

    assert driver.find_element(*RegisterPage.FIRST_NAME).get_attribute("value") == "Азик"
    assert driver.find_element(*RegisterPage.EMAIL).get_attribute("value") == email
    print("✔ test_successful_registration — PASSED")


def test_empty_form_validation(driver, url):
    RegisterPage(driver, url).open()
    driver.find_element(*RegisterPage.SUBMIT).click()
    assert driver.current_url.endswith("register.html")
    print("✔ test_empty_form_validation — PASSED")


if __name__ == "__main__":
    tmp_dir = tempfile.mkdtemp()
    html_path = os.path.join(tmp_dir, "register.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(HTML)

    url = "file:///" + html_path.replace("\\", "/")
    print("Форма:", url)

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        test_successful_registration(driver, url)
        test_empty_form_validation(driver, url)
        print("\nВсе тесты пройдены!")
    finally:
        print("Пауза 10 секунд, чтобы увидеть результат...")
        time.sleep(10)
        driver.quit()
        print("Браузер закрыт.")