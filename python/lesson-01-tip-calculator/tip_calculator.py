total_bill = input("Welcome to the tip calculator!\nWhat was the total bill?\n")

tip_percentage = input("What percentage tip would you like to give?\n")

num_people = input("How many people to split the bill?\n")

total_bill_float = float(total_bill)
tip_percentage_float = float(tip_percentage)
num_people_int = int(num_people)

total_bill_with_tip = total_bill_float * (1 + tip_percentage_float / 100)
per_person_bill = total_bill_with_tip / num_people_int

print(f"Each person should pay: ${round(per_person_bill, 2)}")
