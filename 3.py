
import os
import logging
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("registration.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

options = webdriver.ChromeOptions()
options.add_argument("--allow-file-access-from-files")
driver = webdriver.Chrome(options=options)

try:
    driver.maximize_window()

    html_path = os.path.abspath("register.html")
    print("Загружаю:", html_path)
    driver.get(f"file:///{html_path}")

    wait = WebDriverWait(driver, 10)

    wait.until(EC.presence_of_element_located((By.ID, "firstName"))).send_keys("Азик")
    driver.find_element(By.ID, "lastName").send_keys("Азиков")
    driver.find_element(By.ID, "email").send_keys("azik@example.com")
    driver.find_element(By.ID, "password").send_keys("Azik_5")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    logging.info("Форма заполнена и отправлена.")
    time.sleep(3)

finally:
    driver.quit()
    logging.info("Браузер закрыт.")