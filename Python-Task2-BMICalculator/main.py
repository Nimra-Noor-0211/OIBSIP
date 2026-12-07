print("===== BMI CALCULATOR =====")

name = input("Enter your name: ")

weight = float(input("Enter your weight in kg: "))

height = float(input("Enter your height in meters: "))
bmi = weight / (height ** 2)

print("\n===== BMI RESULT =====")
print("Name:", name)
print("Your BMI is:", round(bmi, 2))

if bmi < 18.5:
    category = "Underweight"

elif bmi < 25:
    category = "Normal weight"

elif bmi < 30:
    category = "Overweight"

else:
    category = "Obese"

print("BMI Category:", category)


print("===== BMI CALCULATOR =====")

name = input("Enter your name: ")

try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters: "))

    if weight <= 0 or height <= 0:
        print("Error: Weight and height must be greater than zero.")

    else:
        # Calculate BMI
        bmi = weight / (height ** 2)

        print("\n===== BMI RESULT =====")
        print("Name:", name)
        print("Your BMI is:", round(bmi, 2))

        # Classify BMI
        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        print("BMI Category:", category)

except ValueError:
    print("Error: Please enter valid numeric values for weight and height.")
