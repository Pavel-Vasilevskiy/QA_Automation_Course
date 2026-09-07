def test_should_not_be_found():
    assert True

def example_test():
    assert True

def test_user_exists():
    users = ["Pasha", "Anna", "John"]

    assert "Pasha" in users

def test_response_contains_key():
    response = {
        "id": 1,
        "name": "Pasha"
    }

    assert "name" in response

def test_error_not_present():
    message = "Login Successfully"

    assert "error" not in message

def test_user_not_found():
    user = None

    assert user is None

def test_status_code():
    actual_status = 204
    expected_status = 200 

    assert actual_status == 200 or 201 or 202 or 204, (
        f"Expected status {expected_status}, "
        f"but got {actual_status}"
    )

def test_dictionary_contains_key():
    user = {
        "id": 1,
        "name": "Pasha"
    }

    assert "name" in user


def test_none():
    user = None

    assert user is None