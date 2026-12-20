# QA Automation Course — Python

Личный репозиторий для закрепления Python на практике и отработки Git-процесса
(первый этап курса QA Automation).

## Источник обучения

**Курс:** [100 Days of Code: The Complete Python Pro Bootcamp](https://www.udemy.com/course/100-days-of-code/) — Angela Yu (Udemy).

Весь код в репозитории написан мной самостоятельно. AI используется только для
объяснений, поиска ошибок и ревью Pull Request'ов.

## Структура репозитория

```
python/                      # практические задания по Python
  lesson-01-tip-calculator/
  lesson-02-rollercoaster/
  ...
tests/                       # практика с pytest
requirements.txt
README.md
```

## Задания

| Урок | Тема | Файлы |
|------|------|-------|
| 01 | Типы данных, ввод/вывод, приведение типов | [tip_calculator.py](python/lesson-01-tip-calculator/tip_calculator.py) |
| 02 | Условия `if / elif / else`, вложенные условия | [rollercoaster.py](python/lesson-02-rollercoaster/rollercoaster.py) |
| 03 | Оператор `%`, проверка чётности | [odd_or_even.py](python/lesson-03-odd-or-even/odd_or_even.py) |
| 04 | Условия с диапазонами, `round()` | [bmi_calculator.py](python/lesson-04-bmi-calculator/bmi_calculator.py) |
| 05 | Множественные условия, подсчёт суммы | [pizza_order.py](python/lesson-05-pizza-order/pizza_order.py) |
| 06 | Циклы, функции, работа с JSON-файлом | [case_manager.py](python/lesson-06-test-case-manager/case_manager.py) |
| 07 | Функции, циклы `while` | [pirates.py](python/lesson-07-pirates/pirates.py), [pirates_v2.py](python/lesson-07-pirates/pirates_v2.py) |
| 08 | Рекурсия | [recursion.py](python/lesson-08-recursion/recursion.py) |
| 09 | Модули, модуль `turtle`, `random` | [turtle_project.py](python/lesson-09-turtle/turtle_project.py), [turtle_square.py](python/lesson-09-turtle/turtle_square.py), [random_dots.py](python/lesson-09-turtle/random_dots.py) |
| 10 | ООП, классы, декораторы, lambda | [oop.py](python/lesson-10-oop-and-functions/oop.py), [classes.py](python/lesson-10-oop-and-functions/classes.py), [decorators.py](python/lesson-10-oop-and-functions/decorators.py), [lambda_functions.py](python/lesson-10-oop-and-functions/lambda_functions.py) |

## Git-процесс

Каждое задание (или логическая группа заданий) оформляется так:

1. Ветка от `main`: `feature/lesson-NN-<тема>` (например, `feature/lesson-11-lists`)
2. Коммит(ы) с понятным описанием и `git push`
3. Pull Request в `main` с названием вида `Lesson NN: <тема>`
4. Ревью PR через AI в Cursor
5. Правки по замечаниям отдельными коммитами
6. Merge в `main`

## Запуск

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

python python/lesson-01-tip-calculator/tip_calculator.py
pytest tests
```
