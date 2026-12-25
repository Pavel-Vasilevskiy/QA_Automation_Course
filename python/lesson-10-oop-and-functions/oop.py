class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"Object of class Person was created: {name} age - {age} ")

    def say_hello(self):
        print("Hello World")

    def say(self, message):
        print(f"Person says: {message}")

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")



p1 = Person("Pavlo", "34")
p2 = Person("Oksana", "27")
p3 = Person("Nelya","4")

p1.say_hello()
p2.display()
p3.say(f"My Name is {p3.name}, and I am {p3.age} years oldd. My parents are {p1.name}, and {p2.name}")
