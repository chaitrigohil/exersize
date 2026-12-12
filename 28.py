# Get inputs from the user
age = int(input("Enter passenger age: "))
print("Travel Classes: Sleeper, 3AC, 2AC, 1AC")
travel_class = input("Enter travel class: ").strip().upper()

# Step 1: Determine base fare using an if-elif-else ladder for travel class
if travel_class == "SLEEPER":
    base_fare = 500
elif travel_class == "3AC":
    base_fare = 1200
elif travel_class == "2AC":
    base_fare = 1800
elif travel_class == "1AC":
    base_fare = 2800
else:
    base_fare = None

# Step 2: Calculate final fare using an if-elif-else ladder for passenger age
if base_fare is None:
    print("Invalid travel class! Please choose Sleeper, 3AC, 2AC, or 1AC.")
elif age < 0:
    print("Invalid age! Age cannot be negative.")
elif age < 5:
    final_fare = 0
    print(f"Category: Infant (Free Travel) | Final Fare: ₹{final_fare}")
elif age <= 12:
    final_fare = base_fare * 0.50  # 50% discount for children
    print(f"Category: Child (50% Off) | Final Fare: ₹{final_fare:.2f}")
elif age >= 60:
    final_fare = base_fare * 0.60  # 40% discount for senior citizens
    print(f"Category: Senior Citizen (40% Off) | Final Fare: ₹{final_fare:.2f}")
else:
    final_fare = base_fare
    print(f"Category: Adult (Full Fare) | Final Fare: ₹{final_fare:.2f}")