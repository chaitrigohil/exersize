def calculate_water_bill():
    # Take water usage input from the user in liters
    liters = float(input("Enter total water consumed (in liters): "))

    # Base meter rent / fixed maintenance charge (in ₹)
    fixed_charge = 50.0

    # Calculate bill using an if-elif-else ladder based on consumption slabs
    if liters < 0:
        print("Invalid input! Water consumption cannot be negative.")
        return
    elif liters <= 5000:
        # ₹0.02 per liter for the first 5,000 liters
        usage_cost = liters * 0.02
    elif liters <= 15000:
        # First 5,000L at ₹0.02 + remaining at ₹0.05 per liter
        usage_cost = (5000 * 0.02) + ((liters - 5000) * 0.05)
    elif liters <= 30000:
        # First 5,000L at ₹0.02 + next 10,000L at ₹0.05 + remaining at ₹0.08 per liter
        usage_cost = (5000 * 0.02) + (10000 * 0.05) + ((liters - 15000) * 0.08)
    else:
        # Above 30,000 liters: ₹0.12 per liter for the extra usage
        usage_cost = (5000 * 0.02) + (10000 * 0.05) + (15000 * 0.08) + ((liters - 30000) * 0.12)

    total_bill = fixed_charge + usage_cost

    # Display the bill breakdown
    print("\n--- Water Bill Summary ---")
    print(f"Consumption   : {liters:.2f} liters")
    print(f"Usage Charges : ₹{usage_cost:.2f}")
    print(f"Fixed Charge  : ₹{fixed_charge:.2f}")
    print(f"Total Payable : ₹{total_bill:.2f}")


# Run the calculator
calculate_water_bill()