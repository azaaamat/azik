
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get("https://practicetestautomation.com/practice-test-login/")
    wait = WebDriverWait(driver, 10)

    username = wait.until(EC.presence_of_element_located((By.ID, "username")))
    username.send_keys("Azik")
    print("✔ Найдено по ID: поле Username, введено 'Azik'")

    password = driver.find_element(By.XPATH, "//input[@name='password']")
    password.send_keys("Azik_5")
    print("✔ Найдено по XPath: поле Password, введён пароль")

    submit = driver.find_element(By.CSS_SELECTOR, "#submit")
    submit.click()
    print("✔ Найдено по CSS Selector: кнопка Submit")

    logout = wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(),'Log out')]")))
    print("✔ Login Successful! Найдена кнопка Logout")

finally:
    driver.quit()
    print("Браузер закрыт.")