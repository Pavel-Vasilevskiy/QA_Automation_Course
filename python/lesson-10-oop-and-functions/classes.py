class Car:
    def __init__(self, manufacturer, model, year, fuel_type, engine=None):
        self.manufacturer = manufacturer
        self.model = model
        self.year = year
        self.fuel_type = fuel_type
        self.engine = engine  # объём двигателя в литрах, None для электромобиля

    def __str__(self):
        engine = f"{self.engine} L" if self.engine is not None else "-"
        return (f"Car: {self.manufacturer} {self.model}\n"
                f"Engine capacity: {engine}\n"
                f"Year: {self.year}\n"
                f"Fuel type: {self.fuel_type}")


class User:
    def __init__(self, first_name, last_name, car=None):
        self.first_name = first_name
        self.last_name = last_name
        self.car = car  # композиция: User "имеет" Car

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        car_info = str(self.car) if self.car else "Car: -"
        return (f"------Driver-info------\n"
                f"Name: {self.get_full_name()}\n"
                f"{car_info}\n"
                f"-----------------------")


all_users = [
    User("Pavlo", "Vasilevskiy", Car("Cadillac", "Escalade", 2025, "Hybrid", 6.4)),
    User("Oksana", "Vasilevska", Car("Nissan", "Rogue", 2025, "Gasoline", 2.6)),
    User("Neonila", "Vasilevska", Car("Audi", "Q8 e-tron", 2022, "Electric")),
    User("Neonila2", "Vasilevska", Car("BMW", "X5", 2023, "Gasoline", 3.0)),
    User("Neonila3", "Vasilevska", Car("Suzuki", "Vitara", 2005, "Diesel", 2.5)),
    User("Neonila4", "Vasilevska", Car("Citroen", "C4", 2021, "Hybrid", 1.6)),
]


def ask_number(prompt, number_type, allow_empty=False):
    """Спрашивает число, пока пользователь не введёт корректное значение."""
    while True:
        value = input(prompt).strip()
        if allow_empty and not value:
            return None
        try:
            return number_type(value)
        except ValueError:
            print("Please enter a number.")


def add_user():
    first_name = input("First name: ").strip()
    last_name = input("Last name: ").strip()
    manufacturer = input("Car manufacturer: ").strip()
    model = input("Model: ").strip()
    year = ask_number("Year: ", int)
    fuel_type = input("Fuel type: ").strip()
    engine = ask_number("Engine capacity (leave empty for electric): ", float, allow_empty=True)

    car = Car(manufacturer, model, year, fuel_type, engine)
    all_users.append(User(first_name, last_name, car))
    print(f"User {first_name} {last_name} added.")


def show_all_users():
    for user in all_users:
        print(user)


def search_fuel_type():
    search_fuel = input("What fuel do you want to find? ").strip().lower()
    found = [user for user in all_users
             if user.car and user.car.fuel_type.lower() == search_fuel]

    if not found:
        print("No users found with this fuel type.")
    for user in found:
        print(user)


def main():
    while True:
        print("1. Add a new user")
        print("2. Show all the users")
        print("3. Search by fuel type")
        print("4. Exit")

        choice = input("What do you want to do? ").strip()

        if choice == "1":
            add_user()
        elif choice == "2":
            show_all_users()
        elif choice == "3":
            search_fuel_type()
        elif choice == "4":
            break
        else:
            print("Unknown option, please choose 1-4.")


if __name__ == "__main__":
    main()
