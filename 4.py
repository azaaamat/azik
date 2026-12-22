1
import unittest
import time
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("registration_test.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

URL = "https://automationexercise.com/"
WAIT = 10


class RegistrationTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(URL)
        self.wait = WebDriverWait(self.driver, WAIT)
        logging.info("Браузер открыт, страница регистрации загружена.")

    def tearDown(self):
        self.driver.quit()
        logging.info("Браузер закрыт.")

    def register_user(self, email, first_name, last_name, password,
                      address, city, state, zipcode, country, phone):
        driver = self.driver

        email_field = self.wait.until(
            EC.presence_of_element_located((By.ID, "email_create"))
        )
        email_field.send_keys(email)

        driver.find_element(By.ID, "SubmitCreate").click()

        try:
            self.wait.until(
                EC.presence_of_element_located((By.ID, "customer_firstname"))
            )
            logging.info("Форма регистрации загружена.")
        except TimeoutException:
            self.fail("Форма регистрации не загрузилась вовремя!")

        driver.find_element(By.ID, "customer_firstname").send_keys(first_name)
        driver.find_element(By.ID, "customer_lastname").send_keys(last_name)
        driver.find_element(By.ID, "passwd").send_keys(password)
        driver.find_element(By.ID, "address1").send_keys(address)
        driver.find_element(By.ID, "city").send_keys(city)

        state_dropdown = driver.find_element(By.ID, "id_state")
        for option in state_dropdown.find_elements(By.TAG_NAME, "option"):
            if option.text == state:
                option.click()
                break

        driver.find_element(By.ID, "postcode").send_keys(zipcode)

        country_dropdown = driver.find_element(By.ID, "id_country")
        for option in country_dropdown.find_elements(By.TAG_NAME, "option"):
            if option.text == country:
                option.click()
                break

        driver.find_element(By.ID, "phone_mobile").send_keys(phone)

        # Клик "Register"
        driver.find_element(By.ID, "submitAccount").click()
        logging.info(f"Данные отправлены: {email}")


    def test_successful_registration(self):
        email = f"test_user{int(time.time())}@example.com"
        self.register_user(
            email=email,
            first_name="John",
            last_name="Doe",
            password="password123",
            address="123 Main Street",
            city="Anytown",
            state="Alaska",
            zipcode="99501",
            country="United States",
            phone="1234567890"
        )

        try:
            self.wait.until(
                EC.presence_of_element_located((By.CLASS_NAME, "info-account"))
            )
            success_message = self.driver.find_element(
                By.CLASS_NAME, "info-account"
            ).text
            self.assertIn("Welcome to your account", success_message)
            logging.info("✔ Регистрация прошла успешно.")
        except TimeoutException:
            self.fail("Не удалось найти сообщение об успешной регистрации!")

    def test_registration_with_invalid_email(self):
        driver = self.driver
        email_field = self.wait.until(
            EC.presence_of_element_located((By.ID, "email_create"))
        )
        email_field.send_keys("invalid-email-format")
        driver.find_element(By.ID, "SubmitCreate").click()

        try:
            error = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".alert-danger"))
            )
            self.assertTrue(error.is_displayed())
            logging.info("✔ Негативный тест пройден: показана ошибка валидации.")
        except TimeoutException:
            self.fail("Ожидалось сообщение об ошибке валидации email!")


if __name__ == "__main__":
    unittest.main(verbosity=2)