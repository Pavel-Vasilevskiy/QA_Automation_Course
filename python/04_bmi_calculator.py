height = float(input("Enter your height in m: "))
weight = int(input("Enter your weight in kg: "))

result = round(weight / (height * height), 1)

if result <= 18.4:
    print(f"Your BMI is {result} points. You are underweight.")
elif 18.5 <= result <= 25:
    print(f"Your BMI is {result} points. You have normal weight!")
elif 25.1 <= result <= 30:
    print(f"Your BMI is {result} points. You are overweight.")
elif 30.1 <= result <= 35:
    print(f"Your BMI is {result} points. You are obese.")
else:
    print(f"Your BMI is {result} points. You are clinically obese!")