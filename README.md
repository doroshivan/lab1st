# Калькулятор (Python CI Demo)

[![Python CI Application](https://github.com/doroshivan/lab1st/actions/workflows/python-app.yml/badge.svg)](https://github.com/doroshivan/lab1st/actions/workflows/python-app.yml)

Простий модуль калькулятора на Python з автоматизованим тестуванням (`unittest`) та перевіркою стилю коду (`flake8`) через GitHub Actions.

## Функціонал
- Додавання двох чисел (`add(x, y)`)
- Віднімання двох чисел (`subtract(x, y)`)
- Автоматичний запуск лінтера та unit-тестів при `push` і `pull_request`

## Запуск тестів
```bash
python -m unittest test_calculator.py