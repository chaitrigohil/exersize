# Get inputs from the user
num1 = float(input("Enter the first number: "))
operator = input("Enter operator (+, -, *, /, %, **): ").strip()
num2 = float(input("Enter the second number: "))

# Perform calculation using an if-elif-else ladder
if operator == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operator == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operator == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operator == "/":
    if num2 == 0:
        print("Error: Cannot divide by zero.")
    else:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
elif operator == "%":
    if num2 == 0:
        print("Error: Cannot find modulus with zero.")
    else:
        result = num1 % num2
        print(f"{num1} % {num2} = {result}")
elif operator == "**":
    result = num1 ** num2
    print(f"{num1} ** {num2} = {result}")
else:
    print("Invalid operator! Please choose from +, -, *, /, %, or **.")