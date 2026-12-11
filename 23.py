correct_password = "admin123"
entered_password = ""

while entered_password != correct_password:
    entered_password = input("Enter your password: ")
    
    if entered_password != correct_password:
        print("Incorrect password! Try again.")

print("Access granted! Welcome.")