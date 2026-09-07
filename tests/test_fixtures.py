import pytest

@pytest.fixture
def user():
    print("Створюємо користувача")
    return{
        "name": "Pavlo",
        "age": 34
    }

def test_user_name(user):
    print("запускаємо test_username")
    assert user["name"] == "Pavlo"

def test_user_age(user):
    print("запускаємо test_user_age")
    assert user["age"] == 34
