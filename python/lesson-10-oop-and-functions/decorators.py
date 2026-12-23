from functools import wraps


def select(func):
    @wraps(func)  # сохраняет имя и docstring исходной функции
    def wrapper(*args, **kwargs):  # принимает любые аргументы
        print("**************************")
        result = func(*args, **kwargs)
        print("**************************")
        return result  # не теряем возвращаемое значение
    return wrapper


@select
def hello():
    print("Hello World")


@select
def add(a, b):
    """Returns the sum of two numbers."""
    return a + b


if __name__ == "__main__":
    hello()
    print(add(2, 3))
    print(add.__name__, "-", add.__doc__)  # благодаря @wraps: add - Returns the sum...
