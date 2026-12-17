import pytest

@pytest.fixture(scope="module")
def user():
    print("\nSETUP USER")

    yield{
        "name": "Pavlo",
        "age": 34
    }

    print("\n TEARDOWN USER!")

@pytest.fixture
def db_connection():
    print("\n SETUP: Створюємо з'єднання з базою даних")
    connection = "database connected"
    yield connection
    print("\n TEARDOWN: Закриваємо з'єднання з базою даних")

@pytest.fixture(scope="session")
def application():
    print("\n SETUP APPLICATION")

    yield "Application started"

    print("\n TEARDOWN APPLICATION")

def test_application_started(application):
    print("TEST: Application is running")
    assert application == "Application started"

def test_application_second_check(application):
    print("TEST: Application is still running")
    assert application == "Application started"

def test_user_name(user):
    print("запускаємо test_username")
    assert user["name"] == "Pavlo"

def test_user_age(user):
    print("запускаємо test_user_age")
    assert user["age"] == 34

def test_database_connection(db_connection):
    print("\n TEST: запускаємо test_database_connection")

    assert db_connection == "database connected"