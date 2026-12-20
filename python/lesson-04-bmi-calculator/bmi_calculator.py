height = float(input("Enter your height in m: "))
weight = int(input("Enter your weight in kg: "))

result = round(weight / (height * height), 1)

if result <= 18.5:
    print(f"Your BMI is {result} . You are underweight.")
elif result <= 25:
    print(f"Your BMI is {result} . You have normal weight!")
elif result <= 30:
    print(f"Your BMI is {result} . You are overweight.")
elif result <= 35:
    print(f"Your BMI is {result} . You are obese.")
else:
    print(f"Your BMI is {result} . You are clinically obese!")