# QA Automation Course — Python

Личный репозиторий для закрепления Python на практике и отработки Git-процесса
(первый этап курса QA Automation).

## Источник обучения

**Курс:** [100 Days of Code: The Complete Python Pro Bootcamp](https://www.udemy.com/course/100-days-of-code/) — Angela Yu (Udemy).

Урок 06 — мой собственный мини-проект, не задание курса.

## Использование AI

AI (Claude) используется для объяснений, поиска ошибок и ревью Pull Request'ов.
Коммиты, в которых AI менял файлы, помечены строкой `Co-Authored-By: Claude`:

- структура репозитория, README и удаление неиспользуемых импортов (PR #1, #2);
- финальные правки урока 09 после ревью (PR #10);
- урок 10: версия, переписанная AI (PR #11), отменена через `git revert`, код
  доработан самостоятельно (PR #12). AI сгенерировал часть тестовых данных в `users.json`.

## Структура репозитория

```
python/                      # практические задания по Python
  lesson-01-tip-calculator/
  lesson-02-rollercoaster/
  ...
  lesson-10-oop-and-functions/
tests/                       # практика с pytest
pytest.ini                   # настройки pytest и маркеры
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
| 06 | Собственный мини-проект: циклы, функции, работа с JSON-файлом | [case_manager.py](python/lesson-06-test-case-manager/case_manager.py) |
| 07 | Функции, циклы `while` | [pirates.py](python/lesson-07-pirates/pirates.py) |
| 08 | Рекурсия | [recursion.py](python/lesson-08-recursion/recursion.py) |
| 09 | Модули, модуль `turtle`, `random` | [turtle_project.py](python/lesson-09-turtle/turtle_project.py), [turtle_spiral.py](python/lesson-09-turtle/turtle_spiral.py), [random_dots.py](python/lesson-09-turtle/random_dots.py) |
| 10 | ООП, классы, хранение данных в JSON, декораторы, lambda | [oop.py](python/lesson-10-oop-and-functions/oop.py), [classes.py](python/lesson-10-oop-and-functions/classes.py), [decorators.py](python/lesson-10-oop-and-functions/decorators.py), [lambda_functions.py](python/lesson-10-oop-and-functions/lambda_functions.py) |

## Практика с pytest

| Тема | Файлы |
|------|-------|
| Обнаружение и структура тестов | [test_discovery.py](tests/test_discovery.py), [test_first.py](tests/test_first.py), [test_example.py](tests/test_example.py) |
| `assert` и `pytest.raises` | [test_asserts.py](tests/test_asserts.py), [test_assertions.py](tests/test_assertions.py) |
| Фикстуры: scope, `yield`, зависимости, `conftest.py` | [conftest.py](tests/conftest.py), [test_fixtures.py](tests/test_fixtures.py), [test_fixtures_num_2.py](tests/test_fixtures_num_2.py), [test_fixtures_with_yield.py](tests/test_fixtures_with_yield.py), [test_fixture_dependencies.py](tests/test_fixture_dependencies.py), [test_scope_class.py](tests/test_scope_class.py) |
| Параметризация | [test_parametrize.py](tests/test_parametrize.py), [test_drone_combinations.py](tests/test_drone_combinations.py), [test_user_flow.py](tests/test_user_flow.py) |
| Маркеры `smoke` и `regression` | [test_markers.py](tests/test_markers.py) |

## Git-процесс

Уроки 01–10 изначально были добавлены прямо в `main`, их доработка шла через
Pull Request'ы. Каждое новое задание (или логическая группа заданий) оформляется так:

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
pytest tests -m smoke
```
