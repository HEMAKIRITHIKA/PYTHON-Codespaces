number=input("Enter a number:")
if number==number[::-1]:
    print(f"{number} is a palindorme")
else:
    print(f"{number} is not a palindrome")