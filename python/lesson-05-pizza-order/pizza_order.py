print("Welcome to Pizza Deliveries!")
size = input("What size pizza do you want? Type: S/M/L ").upper()
add_pepperoni = input("Do you want pepperoni? Y/N ").upper()
extra_cheese = input("Do you want extra cheese? Y/N ").upper()

total_bill = 0

if size == "L":
    total_bill += 25
    if add_pepperoni == "Y":
        total_bill += 3
elif size == "M":
    total_bill += 20
    if add_pepperoni == "Y":
        total_bill += 3
elif size == "S":
    total_bill += 15
    if add_pepperoni == "Y":
        total_bill += 2
if extra_cheese == "Y":
    total_bill += 1

print(f"Your final bill is: ${total_bill}")

