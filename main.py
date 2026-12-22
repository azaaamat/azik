from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get("https://ya.ru")

    box = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='text']"))
    )

    box.send_keys("Python programming")
    box.send_keys(Keys.ENTER)


    results = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "li.serp-item"))
    )
    assert results.is_displayed(), "Результаты не отображаются!"
    print("✔ Результаты поиска отображаются")
    print("Заголовок:", driver.title)

    time.sleep(5)

finally:
    driver.quit()
    print("Браузер закрыт.")