"""
Практическая работа №7 — исправленный вариант для pytest и GitHub Actions
"""

import os
import tempfile
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

INDEX_HTML = """<!DOCTYPE html>
<html lang="ru">
<head><meta charset="UTF-8"><title>To-Do List</title></head>
<body>
    <h1>Список задач</h1>
    <input type="text" id="taskInput" placeholder="Новая задача">
    <button id="addBtn">Добавить</button>
    <ul id="taskList"></ul>
    <script>
        const input = document.getElementById("taskInput");
        const btn = document.getElementById("addBtn");
        const list = document.getElementById("taskList");
        btn.addEventListener("click", () => {
            if (input.value.trim() === "") return;
            const li = document.createElement("li");
            li.textContent = input.value;
            li.className = "task-item";
            list.appendChild(li);
            input.value = "";
        });
    </script>
</body>
</html>"""


@pytest.fixture
def driver():
    """Фикстура: создаёт браузер и открывает страницу."""
    tmp_dir = tempfile.mkdtemp()
    html_path = os.path.join(tmp_dir, "index.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(INDEX_HTML)
    url = "file:///" + html_path.replace("\\", "/")

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    driver.get(url)
    yield driver
    driver.quit()


def test_add_task(driver):
    """Добавление одной задачи."""
    driver.find_element(By.ID, "taskInput").send_keys("Купить молоко")
    driver.find_element(By.ID, "addBtn").click()

    tasks = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "task-item"))
    )
    assert len(tasks) == 1
    assert tasks[0].text == "Купить молоко"


def test_add_multiple_tasks(driver):
    """Добавление нескольких задач."""
    tasks_to_add = ["Задача 1", "Задача 2", "Задача 3"]
    for task in tasks_to_add:
        driver.find_element(By.ID, "taskInput").send_keys(task)
        driver.find_element(By.ID, "addBtn").click()

    tasks = driver.find_elements(By.CLASS_NAME, "task-item")
    assert len(tasks) == 3
    assert [t.text for t in tasks] == tasks_to_add


def test_empty_task_not_added(driver):
    """Пустая задача не добавляется."""
    driver.find_element(By.ID, "addBtn").click()
    tasks = driver.find_elements(By.CLASS_NAME, "task-item")
    assert len(tasks) == 0