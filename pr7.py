"""
Практическая работа №7 — всё в одном файле
Тема: Автоматизация E2E-тестирования веб-приложения с использованием Selenium и GitHub Actions
Дисциплина: Поддержка и тестирование программных модулей
Специальность: 09.02.07 Информационные системы и программирование
"""

import os
import tempfile
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ============================================================
# 1. HTML-приложение To-Do List (создаётся автоматически)
# ============================================================
INDEX_HTML = """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>To-Do List</title>
</head>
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
</html>
"""

# ============================================================
# 2. Workflow для GitHub Actions
# ============================================================
WORKFLOW_YML = """name: Selenium Tests

on:
  push:
    branches: [ main, master ]
  pull_request:
    branches: [ main, master ]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: Клонирование репозитория
        uses: actions/checkout@v4

      - name: Установка Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Установка зависимостей
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: Запуск тестов
        run: pytest --html=report.html --self-contained-html -v

      - name: Загрузка отчёта
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: selenium-report
          path: report.html
"""


# ============================================================
# 3. E2E-тесты (функции)
# ============================================================
def test_add_task(driver):
    """Добавление одной задачи."""
    input_field = driver.find_element(By.ID, "taskInput")
    input_field.send_keys("Купить молоко")
    driver.find_element(By.ID, "addBtn").click()

    tasks = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "task-item"))
    )
    assert len(tasks) == 1, f"Ожидалась 1 задача, найдено {len(tasks)}"
    assert tasks[0].text == "Купить молоко", f"Текст задачи: {tasks[0].text}"


def test_add_multiple_tasks(driver):
    """Добавление нескольких задач."""
    tasks_to_add = ["Задача 1", "Задача 2", "Задача 3"]
    for task in tasks_to_add:
        driver.find_element(By.ID, "taskInput").send_keys(task)
        driver.find_element(By.ID, "addBtn").click()

    tasks = driver.find_elements(By.CLASS_NAME, "task-item")
    assert len(tasks) == 3, f"Ожидалось 3 задачи, найдено {len(tasks)}"
    assert [t.text for t in tasks] == tasks_to_add


def test_empty_task_not_added(driver):
    """Пустая задача не добавляется."""
    driver.find_element(By.ID, "addBtn").click()
    tasks = driver.find_elements(By.CLASS_NAME, "task-item")
    assert len(tasks) == 0, f"Пустая задача не должна добавляться, найдено {len(tasks)}"


# ============================================================
# 4. Запуск
# ============================================================
if __name__ == "__main__":
    # Создаём index.html во временной папке
    tmp_dir = tempfile.mkdtemp()
    html_path = os.path.join(tmp_dir, "index.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(INDEX_HTML)

    url = "file:///" + html_path.replace("\\", "/")
    print("Приложение:", url)

    # Запуск браузера в headless-режиме
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)

    tests = [
        ("test_add_task", test_add_task),
        ("test_add_multiple_tasks", test_add_multiple_tasks),
        ("test_empty_task_not_added", test_empty_task_not_added),
    ]

    passed = 0
    failed = 0

    print("\n=== Запуск E2E-тестов To-Do List ===\n")
    try:
        for name, func in tests:
            driver.get(url)  # очищаем страницу перед каждым тестом
            try:
                func(driver)
                print(f"✔ {name} — PASSED")
                passed += 1
            except Exception as e:
                print(f"✘ {name} — FAILED: {e}")
                failed += 1
    finally:
        driver.quit()

    print(f"\n=== Итог: {passed} passed, {failed} failed ===")

    # Создаём файлы для GitHub Actions
    os.makedirs(".github/workflows", exist_ok=True)
    with open(".github/workflows/selenium.yml", "w", encoding="utf-8") as f:
        f.write(WORKFLOW_YML)
    with open("requirements.txt", "w", encoding="utf-8") as f:
        f.write("selenium>=4.15.0\npytest>=7.0\npytest-html>=4.0\n")

    print("\nФайлы для GitHub Actions созданы:")
    print("  .github/workflows/selenium.yml")
    print("  requirements.txt")