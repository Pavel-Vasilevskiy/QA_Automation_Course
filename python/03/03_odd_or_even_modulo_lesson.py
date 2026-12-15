number = int(input("Which number do you want to check? \n"))

if number % 2 == 0:
    print(f"Number {number} is an even number!")
elif number % 2 == 1:
    print(f"Number {number} is an odd number!")
elif number % 3 == 1:
    print(f"Number {number} is an odd number!")
else:
    print(f"Number {number} is an odd number!")