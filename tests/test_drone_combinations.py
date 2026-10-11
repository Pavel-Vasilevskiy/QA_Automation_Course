import pytest
from test_data import drone_data

# перший варіант
@pytest.mark.parametrize("min_speed", [50, 70])
@pytest.mark.parametrize("min_height", [1000, 1100])
def test_drone_specs_first_test(min_speed, min_height):
    for drone in drone_data:
        assert drone["max_speed"] >= min_speed
        assert drone["max_height"] >= min_height

# другий варіант
@pytest.mark.parametrize("drone", drone_data)
@pytest.mark.parametrize("min_speed", [50, 70])
@pytest.mark.parametrize("min_height", [1000, 1100])
def test_drone_specs_second_test(drone, min_speed, min_height):
    assert drone["max_speed"] >= min_speed
    assert drone["max_height"] >= min_height


@pytest.mark.parametrize(
    "drone_name, min_weight, min_distance",[
        ("Mark_1", 500, 2.0),
        ("Mark_2", 700, 1.9),
        ("Mark_3", 300, 1.5),
    ]
)
@pytest.mark.regression
def test_drone_weight_distance(drone_name, min_weight, min_distance):
    selected_drone = None

    for item in drone_data:
        if item["name"] == drone_name:
            selected_drone = item
    assert selected_drone is not None
    assert selected_drone["weight"] >= min_weight
    assert selected_drone["max_distance"] >= min_distance
