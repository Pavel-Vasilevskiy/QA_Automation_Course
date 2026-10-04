import pytest

@pytest.mark.parametrize("number",[1, 2, 3, 4, 5])
def test_positive_numbers(number):
    print(f"\nChecking a number: {number}")

    assert number > 0


@pytest.mark.parametrize(
    "name, age",
    [
        ("Pavel", 30),
        ("Anna", 25),
        ("John", 18),
    ]
)

def test_user_data(database, name, age):
    print(f"\nDatabase: {database}")
    print(f"\nChecking user: {name}, {age}")

    assert isinstance(name, str)
    assert age >=18

