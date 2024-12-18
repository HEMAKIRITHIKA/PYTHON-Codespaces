def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

try:
    marks = float(input("Enter the marks (0 to 100): "))
    
    if 0 <= marks <= 100:
        grade = calculate_grade(marks)
        print(f"The grade for marks {marks} is: {grade}")
    else:
        print("Please enter marks between 0 and 100.")
except ValueError:
    print("Please enter a valid numeric value for marks.")
