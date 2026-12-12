# Get marks from the user
marks = float(input("Enter your marks (0-100): "))

# Check if the marks are within a valid range
if marks < 0 or marks > 100:
    print("Invalid marks! Please enter a value between 0 and 100.")
elif marks >= 90:
    print("Grade: A+ (Outstanding)")
elif marks >= 80:
    print("Grade: A (Excellent)")
elif marks >= 70:
    print("Grade: B+ (Very Good)")
elif marks >= 60:
    print("Grade: B (Good)")
elif marks >= 50:
    print("Grade: C (Average)")
elif marks >= 40:
    print("Grade: D (Pass)")
else:
    print("Grade: F (Fail)")