import pytest

sum_check = 2+3
string_check = "Manor Matters"
list_check = ["Android", "iOS"]
user = "Pavlo"



def divide(a, b):
    return a/b

def test_sum_num():
    assert sum_check == 5


def test_string_check():
    assert "Manor" in string_check

def test_list_check():
    assert "Android" in list_check

def test_number_is_greater():
    assert 10 > sum_check

def test_is_user_not_none():
    assert user is not None

def test_returns_five_after_division():
    assert divide(10,2) == 5

def test_zero_division_error():
    with pytest.raises(ZeroDivisionError) as exc_info:
        divide(10, 0)

    assert str(exc_info.value) == "division by zero"

def test_type_error_after_division():
    with pytest.raises(TypeError) as exc_info:
        divide(10, "ABC")

    assert str(exc_info.value) == "unsupported operand type(s) for /: 'int' and 'str'"

def get_user(user_id):
    if user_id <= 0:
        raise ValueError("User ID must be positive")
    return {"id": user_id}

def test_user_id_positive():
    assert {"id": 10} == get_user(10)

def test_user_id_value_error():
    with pytest.raises(ValueError) as exc_info: get_user(0)

    assert str(exc_info.value) == "User ID must be positive" # строка проверяет конкретное сообщение которое я подготовил в функции get_user. Если изменить строку то тест будет падать.
