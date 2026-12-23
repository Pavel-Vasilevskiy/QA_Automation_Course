# Лямбда-вирази - це анонімні функції. Вони невеликі.
# lambda [параметри] : вираз
#
# Lambda не варто присвоювати змінній (PEP 8, E731) - для цього є def.
# Її використовують там, де функцію передають "на місці": sorted, map, filter.

numbers = [5, 2, 8, 1, 9]
words = ["banana", "kiwi", "apple", "cherry"]

print(sorted(words, key=lambda word: len(word)))  # сортування за довжиною
print(list(map(lambda n: n * 2, numbers)))  # кожне число * 2
print(list(filter(lambda n: n % 2 == 0, numbers)))  # тільки парні


# Замикання (closure) і nonlocal - це не lambda, а окрема тема:
# внутрішня функція "пам'ятає" змінну n зовнішньої функції.
def outer():
    n = 5

    def inner():
        nonlocal n
        n += 1
        print(n)
    return inner


fn = outer()
fn()  # 6
fn()  # 7
fn()  # 8
