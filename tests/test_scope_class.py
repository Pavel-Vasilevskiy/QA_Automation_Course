import pytest

@pytest.fixture(scope="class")
def car_test_setup():
    print("\n SETUP: Створюємо авто для тестування")

    yield {
        "brand": "Toyota",
        "model": "Camry",
        "year": 2026,
        "color": "Blue"
    }

    print("\n TEARDOWN: Видаляємо авто для тестування")


class TestCar:
    """Testing a car"""
    def test_car_brand(self, car_test_setup):
        print("\n TEST: перевіряємо марку авто")
        assert car_test_setup["brand"] == "Toyota"

    def test_car_model(self, car_test_setup):
        print("\n TEST: Перевіряємо модель авто")
        assert car_test_setup["model"] == "Camry"

    def test_car_year(self, car_test_setup):
        print("\n TEST: Перевіряємо рік виготовлення авто")
        assert car_test_setup["year"] == 2026

    def test_car_color(self, car_test_setup):
        print("\n TEST: Перевіряємо колір авто")
        assert car_test_setup["color"] != "Blue" # Специально фейлим 1 тест

