import pytest

@pytest.fixture
def database():
    print("\nSETUP: Підключення до бази даних")

    yield "Database connection"

    print("\n TEARDOWN: Відключення від бази даних")
