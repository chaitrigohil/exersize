basic_salary = float(input("Enter your basic salary (₹): "))

if basic_salary < 0:
    print("Invalid salary! Salary cannot be negative.")
elif basic_salary < 15000:
    bonus_rate = 0.05
elif basic_salary <= 30000:
    bonus_rate = 0.10
elif basic_salary <= 50000:
    bonus_rate = 0.15
else:
    bonus_rate = 0.20

# Only calculate and print if the salary was valid
if basic_salary >= 0:
    bonus_amount = basic_salary * bonus_rate
    total_salary = basic_salary + bonus_amount

    print("\n--- Salary Breakdown ---")
    print(f"Basic Salary : ₹{basic_salary:,.2f}")
    print(f"Bonus ({int(bonus_rate * 100)}%)   : ₹{bonus_amount:,.2f}")
    print(f"Total Salary : ₹{total_salary:,.2f}")