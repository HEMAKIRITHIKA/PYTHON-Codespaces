def classify_character(char):
    if char.isupper():
        return "Uppercase"
    elif char.islower():
        return "Lowercase"
    elif char.isdigit():
        return "Digit"
    else:
        return "Special character"

char = input("Enter a character: ")

if len(char) == 1:
    result = classify_character(char)
    print(f"The character '{char}' is a {result}.")
else:
    print("Please enter only one character.")
