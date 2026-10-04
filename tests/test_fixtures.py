import pytest

@pytest.fixture(scope="module")
def user():
    print("Створюємо користувача")
    return{
        "name": "Pavlo",
        "age": 34
    }

@pytest.fixture(scope="module")
def db_connection():
    print("\n SETUP: Створюємо з'єднання з базою даних")
    connection = "database connected"
    yield connection
    print("\n TEARDOWN: Закриваємо з'єднання з базою даних")


def test_user_name(user):
    print("запускаємо test_username")
    assert user["name"] == "Pavlo"

def test_user_age(user):
    print("запускаємо test_user_age")
    assert user["age"] == 34

def test_database_connection(db_connection):
    print("\n TEST: запускаємо test_database_connection")

    assert db_connection == "database connected"




