def triangle_type(a, b, c):
    if a + b > c and a + c > b and b + c > a:
        if a == b == c:
            return "Equilateral"
        elif a == b or b == c or a == c:
            return "Isosceles"
        else:
            return "Scalene"
    else:
        return "Not a valid triangle"

try:
    a = float(input("Enter the first side of the triangle: "))
    b = float(input("Enter the second side of the triangle: "))
    c = float(input("Enter the third side of the triangle: "))

    if a > 0 and b > 0 and c > 0:
        result = triangle_type(a, b, c)
        print(f"The triangle with sides {a}, {b}, and {c} is: {result}")
    else:
        print("Sides of a triangle must be positive numbers.")
except ValueError:
    print("Please enter valid numeric values for the sides.")
