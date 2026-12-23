class Person:
    def __init__(self, name, age, company=None):
        self.name = name
        self.age = age
        self.company = company

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Company: {self.company or '-'}"

    def say_hello(self):
        print(f"Hello, my name is {self.name}")

    def say(self, message):
        print(f"{self.name} says: {message}")


def main():
    p1 = Person("Alice", 30, "Acme")
    p2 = Person("Bob", 25)
    p3 = Person("Charlie", 41, "Globex")

    for person in (p1, p2, p3):
        print(person)

    p1.say_hello()
    p2.say("Nice to meet you!")


if __name__ == "__main__":
    main()
