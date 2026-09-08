import pytest

@pytest.fixture
def database():
    print("\nSETUP: Підключення до бази даних")

    yield "Database connection"

    print("\n TEARDOWN: Відключення від бази даних")


@pytest.fixture
def user(database):
    print("SETUP: Створення користувача")

    return{
        "name": "Pavel",
        "database": database
    }

def test_user_database(user):
    print("TEST: Перевірка користувача")

    assert user["database"] == "Database connection"
    assert user["name"] == "Pavel"