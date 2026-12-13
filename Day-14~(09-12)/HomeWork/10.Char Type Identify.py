print('''10. Character Type Identifier
Accept a single character and identify it as uppercase alphabet, lowercase alphabet, digit, or special character.
''')
print()

char = input("Enter a Character: ")

if len(char) != 1:
    print("Please enter only one character")
elif char.isalpha() and char.isupper():
    print("UpperCase Alphabet")
elif char.isalpha() and char.islower():
    print("LowerCase Alphabet")
elif char.isdigit():
    print("Numbers")
else:
    print("Special Characters")