import pytest
from test_data import drone_data


@pytest.mark.smoke
def test_drone_names():

    for drone in drone_data:
        assert drone["name"] is not None


@pytest.mark.regression
def test_drone_weight():
    for drone in drone_data:
        assert drone["weight"] > 500

@pytest.mark.smoke
def test_drone_night_vision():
    for drone in drone_data:
        assert isinstance(drone["is_night_vision"], bool) #Can be True or False

@pytest.mark.regression
def test_drone_max_speed():
    for drone in drone_data:
        assert drone["max_speed"] > 40 

 


@pytest.mark.parametrize(
    "drone_name, expected_height",
    [
        ("Mark_1", 1200),
        ("Mark_2", 1500),
        ("Mark_3", 1400),
    ]
)

@pytest.mark.smoke
def test_drone_max_height(drone_name, expected_height):
    selected_drone = None
    for  drone in drone_data:
        if drone["name"] == drone_name:
            selected_drone = drone

    assert selected_drone is not None
    assert selected_drone["max_height"] == expected_height  