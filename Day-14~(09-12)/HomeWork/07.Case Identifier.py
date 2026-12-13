print('''7. Uppercase and Lowercase Identifier
Accept a string and identify whether it contains only uppercase letters,
only lowercase letters, both uppercase and lowercase letters,
or other characters. Use appropriate string methods.
''')
print()

word = input("Enter a Word in any Case: ")

if word.isupper():
    print("Uppercase")
elif word.islower():
    print("Lowercase")
elif (any(char.isupper() for char in word) and
      any(char.islower() for char in word)):
    print("Both Uppercase and Lowercase")
else:
    print("Other Characters")