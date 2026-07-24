import pytest

def test_sum():
    assert 2 + 2 == 4
    print("Test sum passed")

def test_subtraction():
    assert 10 - 5 == 5
    assert 10 - True == 9 
    with pytest.raises(TypeError):
        10 - "test" == ValueError
    assert 100 - 500 == -400

def test_multiplication():
    assert 2 * 2 == 4
    assert 2 * 0 == 0