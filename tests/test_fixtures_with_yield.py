import pytest

@pytest.fixture
def user():
    print("\n SETUP: Створюємо користувача")

    user_data = {
        "name": "Pavel",
        "age": 34
    }

    yield user_data

    print("\n TEARDOWN: Видаляємо користувача")

def test_user_name(user):
    print("\n TEST: Перевіряємо ім'я користувача")
    assert user["name"] == "Pavel"

