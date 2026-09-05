def test_equal():
    assert 10 == 10


def test_not_equal():
    assert 10 != 5


def test_greater_than():
    assert 10 > 5


def test_boolean():
    is_logged_in = True

    assert is_logged_in


def test_false_boolean():
    is_banned = False

    assert not is_banned


def test_string_contains():
    message = "User successfully created"

    assert "successfully" in message


def test_list_contains():
    users = ["Pasha", "Anna", "John"]

    assert "Anna" in users


def test_dictionary_contains_key():
    user = {
        "id": 1,
        "name": "Pasha"
    }

    assert "name" in user


def test_none():
    user = None

    assert user is None


def test_not_in_check():
    users = ["Pasha", "Anna", "John"]
    assert "Alex" not in users