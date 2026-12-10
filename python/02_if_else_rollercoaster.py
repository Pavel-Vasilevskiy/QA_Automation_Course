print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm?"))
user = input("What is your name?")
if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input(f"What is your age {user}?\n"))
    if age < 12:
        print("Please pay 20 ГРИВЕНЬ.")
    elif age <=18:
        print("Please pay 40 ГРИВЕНЬ")
    else:
        print("Please pay $12")
else:
    print("Sorry, you have to grow taller before you can ride.")

