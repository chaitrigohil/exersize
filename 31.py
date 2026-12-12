# Get weight and height from the user
weight = float(input("Enter your weight in kilograms (kg): "))
height = float(input("Enter your height in meters (m): "))

# Validate inputs and classify BMI using an if-elif-else ladder
if weight <= 0 or height <= 0:
    print("Invalid input! Weight and height must be greater than zero.")
else:
    # Calculate BMI
    bmi = weight / (height ** 2)
    print(f"Your BMI is: {bmi:.2f}")

    # Categorize BMI
    if bmi < 18.5:
        print("Category: Underweight")
    elif bmi < 25.0:
        print("Category: Normal")
    elif bmi < 30.0:
        print("Category: Overweight")
    else:
        print("Category: Obese")