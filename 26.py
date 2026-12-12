# Get a single character from the user
char = input("Enter a character: ")

# Check if the input is a single alphabet letter
if len(char) == 1 and char.isalpha():
    # Convert to lowercase to handle both uppercase and lowercase inputs easily
    lower_char = char.lower()
    
    if lower_char in ('a', 'e', 'i', 'o', 'u'):
        print(f"'{char}' is a vowel.")
    else:
        print(f"'{char}' is a consonant.")
else:
    print("Invalid input. Please enter a single alphabet character.")