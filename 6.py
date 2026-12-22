
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(4, 3) == 12
    assert multiply(0, 100) == 0


def test_divide():
    assert divide(10, 2) == 5
    assert divide(9, 3) == 3


def test_divide_by_zero():
    try:
        divide(1, 0)
        assert False, "Ожидалось ValueError"
    except ValueError:
        pass



WORKFLOW_YML = """name: Python Tests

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
        run: pytest -v
"""


if __name__ == "__main__":
    tests = [
        ("test_add", test_add),
        ("test_subtract", test_subtract),
        ("test_multiply", test_multiply),
        ("test_divide", test_divide),
        ("test_divide_by_zero", test_divide_by_zero),
    ]

    passed = 0
    failed = 0

    print("=== Запуск тестов калькулятора ===\n")
    for name, func in tests:
        try:
            func()
            print(f"✔ {name} — PASSED")
            passed += 1
        except AssertionError as e:
            print(f"✘ {name} — FAILED: {e}")
            failed += 1

    print(f"\n=== Итог: {passed} passed, {failed} failed ===")

    import os
    os.makedirs(".github/workflows", exist_ok=True)
    with open(".github/workflows/main.yml", "w", encoding="utf-8") as f:
        f.write(WORKFLOW_YML)
    with open("requirements.txt", "w", encoding="utf-8") as f:
        f.write("pytest>=7.0\n")

    print("\nФайлы для GitHub Actions созданы:")
    print("  .github/workflows/main.yml")
    print("  requirements.txt")