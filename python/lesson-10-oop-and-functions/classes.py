from idlelib.colorizer import color_config
from pydoc import describe

all_users = []

class User:
    def __init__(self, first_name, second_name, car_manufacturer=None, engine = None, model = None, year= None, fuel_type = None):
        self.car_manufacturer = car_manufacturer
        self.engine = engine
        self.model = model
        self.year = year
        self.fuel_type = fuel_type
        self.first_name = first_name
        self.second_name = second_name

    def get_full_name(self):
       return f"{self.first_name} {self.second_name}"


    def describe(self):
        return (f"------Driver-info------\n"
                f"First Name: {self.first_name}\n"
                f"Second Name: {self.second_name}\n"
                f"Car manufacturer: {self.car_manufacturer}\n"
                f"Model {self.model}\n"
                f"Engine capacity: {self.engine}\n"
                f"Year: {self.year}\n"
                f"Fuel Type: {self.fuel_type}\n"
                f"-----------------------")




user1 = User("Pavlo", "Vasilevskiy", "Cadillac", "6.4", "Escalade", "2025", "Hybrid")
user2 = User("Oksana", "Vasilevska", "Nissan", "2.6", "Rouge", "2025", "Gasoline")
user3 = User("Neonila", "Vasilevska", "Audi", "2", "Q7", "2022", "Electro")
user4 = User("Neonila2", "Vasilevska", "BMW", "3", "Q7", "2023", "Gasoline")
user5 = User("Neonila3", "Vasilevska", "Suzuki", "2.5", "Q7", "2005", "Diesel")
user6 = User("Neonila4", "Vasilevska", "Citroen", "1.6", "Q7", "2021", "Hybrid")
all_users.append(user1)
all_users.append(user2)
all_users.append(user3)
all_users.append(user4)
all_users.append(user5)
all_users.append(user6)

# print(user2.get_full_name())
# print(user2.describe())

def search_fuel_type():
    search_fuel = input("What Fuel do you want to find? ")
    for user in all_users:
        if user.fuel_type.lower() == search_fuel.lower():
            print(user.describe())




def show_all_users():
    for user in all_users:
        print(user.describe())


while True:
    print("1. Add a new user")
    print("2. Show all the users")
    print("3. Search the fuel Type")
    print("4. Exit")

    choice = input("What do you want to do?")

    if choice == "1":
        pass
    elif choice == "2":
        show_all_users()
    elif choice == "3":
        search_fuel_type()
    elif choice == "4":
        break

















