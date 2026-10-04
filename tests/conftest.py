import pytest
from test_data import drone_data

@pytest.fixture(scope="session")
def database():
    print("\nSETUP: Підключення до бази даних")

    yield "Database connection"

    print("\n TEARDOWN: Відключення від бази даних")

@pytest.fixture(scope="module")
def drones():
    return drone_data