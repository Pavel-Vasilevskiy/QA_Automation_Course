import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "users.json"

class User:
    def __init__(self, first_name, last_name, car_manufacturer=None, engine = None, model = None, year= None, fuel_type = None):
        self.car_manufacturer = car_manufacturer
        self.engine = engine
        self.model = model
        self.year = year
        self.fuel_type = fuel_type
        self.first_name = first_name
        self.last_name = last_name

    def get_full_name(self):
       return f"{self.first_name} {self.last_name}"


    def describe(self):
        return (f"------Driver-info------\n"
                f"First Name: {self.first_name}\n"
                f"Second Name: {self.last_name}\n"
                f"Car manufacturer: {self.car_manufacturer}\n"
                f"Model {self.model}\n"
                f"Engine capacity: {self.engine}\n"
                f"Year: {self.year}\n"
                f"Fuel Type: {self.fuel_type}\n"
                f"-----------------------")

    def to_dict(self):
        return {
            "first_name": self.first_name,
            "last_name": self.last_name,
            "car_manufacturer": self.car_manufacturer,
            "model": self.model,
            "engine": self.engine,
            "year": self.year,
            "fuel_type": self.fuel_type
        }


def save_users():

    with open(file_path, "r") as file:
        users_data = json.load(file)

    new_user = add_new_user()
    users_data.append(new_user)

    with open(file_path, "w") as file:
        json.dump(users_data, file, indent=4)


def add_new_user():
    new_user = (
        User(input("User\'s first name: "), input("User\'s last name: "), input("Car: "), input("Engine: "), input("Model: "), input("Year: "), input("Fuel type: "))
    )
    return new_user.to_dict()

# def search_fuel_type():
#     search_fuel = input("What Fuel do you want to find? ")
#     users = load_users()
#
#     for user in users:
#         if user["fuel_type"].lower() == search_fuel.lower():
#             print(User(**user).describe())
#
#
# def search_car_manufacturer():
#     search_car = input("What Manufacturer do you want to find? ")
#     users = load_users()
#
#     for user in users:
#         if user["car_manufacturer"].lower() == search_car.lower():
#             print(User(**user).describe())


#універсальна функція пошуку. яка може знайти будь-якого юзера по ключам і велью
def search_users(key, value):
    users = load_users()
    item_counter = 0
    for user in users:
        if user[key].lower() == value.lower():
            print(User(**user).describe())
            item_counter += 1
    if item_counter == 0:
        print("=======================")
        print(f"Item {value.lower()} is not in the database")
        print("=======================")



def show_all_users():
    users = load_users()

    for user in users:
        print(User(**user).describe())

def load_users():

    with open(file_path, "r") as file:
        users_data = json.load(file)

    return users_data

while True:
    print("1. Add a new user")
    print("2. Show all the users")
    print("3. Search users by the fuel Type")
    print("4. Search users by the car manufacturer")
    print("5. Exit")

    choice = input("What do you want to do?: ")

    if choice == "1":
        save_users()
    elif choice == "2":
        show_all_users()
    elif choice == "3":
        search_users("fuel_type",input("What Fuel do you want to find? "))
    elif choice == "4":
        search_users("car_manufacturer", input("What Manufacturer do you want to find? "))
    elif choice == "5":
        break
