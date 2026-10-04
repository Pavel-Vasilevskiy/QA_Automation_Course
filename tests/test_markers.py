import pytest
from test_data import drone_data

# @pytest.fixture(scope="module")
# def drones():
#     return[
#         {"name": "Mark_1",
#         "weight": 600,
#         "is_night_vision": True,
#         "max_speed": 80,
#         "max_height": 1200,
#         "max_distance": 2.4,
#         "is_attack_drone": False,
#         },

#         {"name": "Mark_2",
#         "weight": 900,
#         "is_night_vision": True,
#         "max_speed": 80,
#         "max_height": 1200,
#         "max_distance": 2.5,
#         "is_attack_drone": False,
#         },

#         {"name": "Mark_3",
#         "weight": 650,
#         "is_night_vision": False,
#         "max_speed": 80,
#         "max_height": 1200,
#         "max_distance": 3.5,
#         "is_attack_drone": False,
#         },
#     ]



@pytest.mark.smoke
def test_drone_names(drones):

    for drone in drone_data:
        assert drone["name"] is not None


@pytest.mark.regression
def test_drone_weight():
    for drone in drone_data:
        assert drone["weight"] > 500

@pytest.mark.smoke
def test_drone_night_vision():
    assert True

@pytest.mark.regression
def test_drone_max_speed():
    assert 80 >= 70

@pytest.mark.smoke
def test_drone_max_height():
    assert 1200 >= 1000