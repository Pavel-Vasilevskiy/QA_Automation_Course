import pytest

def login(username, password):
    if not isinstance(username, str):
        raise TypeError("Username must be a string!")
    if not isinstance(password, str):
        raise TypeError("Password must be a string!")
    if username == "":
        raise ValueError("Username is empty!")
    if password == "":
        raise ValueError("Password is empty!")
    if username == "blocked_account":
        return False
    return(
        username == "correct_username"
        and password == "correct_password"
    )

def test_login_success():
    assert login("correct_username", "correct_password")

def test_login_failed():
    assert not login(
        "incorrect_username",
        "incorrect_password"
    )

def test_login_failed_pt2():
    assert login("incorrect_password", "incorrect_username") is False

def test_login_failed_with_invalid_credentials():
    assert login("correct_username", "incorrect_password") is False

def test_login_with_empty_username():
    with pytest.raises(ValueError):
        assert login("", "correct_password")

def test_login_with_empty_password():
    with pytest.raises(ValueError):
        assert login("correct_username", "")
def test_login_with_none_password():
    with pytest.raises(TypeError):
        assert login("correct_username", None)
def test_login_with_zero_password():
    with pytest.raises(TypeError):
        assert login("correct_username", 0)
def test_login_with_float_password():
    with pytest.raises(TypeError):
        assert login("correct_username", 0.0)

def test_login_with_invalid_username():
    assert login("incorrect_username", "correct_password") is False

def test_login_with_invalid_password():
    assert login("correct_username", "incorrect_password") is False

def test_login_with_invalid_username_and_password():
    assert login("incorrect_username", "incorrect_password") is False

def test_login_with_blocked_account():
    assert login("blocked_account", "test") is False
