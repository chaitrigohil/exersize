saved_pin = 1234
balance = 10000

entered_pin = int(input("Enter your 4-digit ATM PIN: "))

if entered_pin == saved_pin:
    amount = int(input("Enter withdrawal amount: "))
    
    if amount <= 0:
        print("Invalid amount! Please enter a value greater than 0.")
    elif amount <= balance:
        balance -= amount
        print(f"Withdrawal successful! Remaining balance: ₹{balance}")
    else:
        print("Insufficient balance!")
else:
    print("Incorrect PIN! Access denied.")