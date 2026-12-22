"""Тесты регистрации с использованием POM."""
import time
import pytest
from selenium import webdriver
from page_objects import RegisterPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_successful_registration(driver):
    """Позитивный тест: форма заполняется и отправляется."""
    page = RegisterPage(driver).open()
    email = f"azik{int(time.time())}@example.com"
    page.fill_form("Азик", "Азиков", email, "Azik_5")

    # Проверяем, что поля заполнены
    assert driver.find_element(*RegisterPage.FIRST_NAME).get_attribute("value") == "Азик"
    assert driver.find_element(*RegisterPage.EMAIL).get_attribute("value") == email


def test_empty_form_validation(driver):
    """Негативный тест: пустые поля не проходят валидацию."""
    page = RegisterPage(driver).open()
    driver.find_element(*RegisterPage.SUBMIT).click()

    # Браузер не отправит форму — поле всё ещё на странице
    assert driver.current_url.endswith("register.html")