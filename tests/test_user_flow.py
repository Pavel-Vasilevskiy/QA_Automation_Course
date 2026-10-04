import pytest
from test_data import drone_data

@pytest.fixture(scope="module")
def drone():
    print("\nSETUP: Створюємо Дрон")


    yield drone_data
    print("\nTEARDOWN: Видаляємо дрон")

@pytest.mark.parametrize(
    "name, weight, is_attack_drone",
    [
        ("Mark_1", 600, False),
        ("Mark_2", 800, False),
        ("Mark_3", 650, False),
    ]
)

def test_drone(drone, name, weight, is_attack_drone):
    print(f"\nTEST: Перевіряємо {name}, {weight}")

    selected_drone = None
    for item in drone:
        if item["name"] == name:
            selected_drone = item
    
    assert selected_drone is not None
    assert selected_drone["name"] == name
    assert selected_drone["weight"] == weight
    assert selected_drone["is_attack_drone"] == is_attack_drone
            

