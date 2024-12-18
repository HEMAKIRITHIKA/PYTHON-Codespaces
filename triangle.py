def is_valid_triangle(a, b, c):
    if a + b > c and a + c > b and b + c > a:
        return True
    else:
        return False

try:
    a = float(input("Enter the first side of the triangle: "))
    b = float(input("Enter the second side of the triangle: "))
    c = float(input("Enter the third side of the triangle: "))

    if a > 0 and b > 0 and c > 0:
        if is_valid_triangle(a, b, c):
            print("The triangle with sides", a, b, c, "is valid.")
        else:
            print("The triangle with sides", a, b, c, "is not valid.")
    else:
        print("Sides of a triangle must be positive numbers.")
except ValueError:
    print("Please enter valid numeric values for the sides.")
