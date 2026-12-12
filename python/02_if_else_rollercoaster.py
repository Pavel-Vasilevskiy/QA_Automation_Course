print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm?"))
user = input("What is your name?")
total_bill = 0
if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input(f"What is your age {user}?\n"))
    if age < 12:
        print("Child ticket is: $5.")
        total_bill += 5
    elif age <=18:
        print("Teenage ticket is: $7.")
        total_bill += 7
    elif 45 <= age <= 55:
        print("Everything is going to be ok. Have a free ride on us! ")
    else:
        print("Adult ticket is $12")
        total_bill += 12

    wants_photo = input("Do you want a photo taken? Y or N.").upper()
    if wants_photo == "Y":
        total_bill += 3
    else:
        pass

    print(f"Please pay ${total_bill} and LET'S RIDEEE!")

else:
    print("Sorry, you have to grow taller before you can ride.")

