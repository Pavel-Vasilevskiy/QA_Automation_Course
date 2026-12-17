from ftplib import parse150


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
        print(f"Name: {self.name}, Age: {self.age}, Company: {self.company}")



p1 = Person()
p2 = Person()
p3 = Person()

p1.say_hello()
