print('''9. Palindrome Checker (Case Insensitive)
Accept a string and check whether it reads the same forward and backward. Ignore uppercase/lowercase differences.
''')
print()

word = input("Enter the Word: ").lower()
if word == word[::-1]:
    print("A Palindrome")
else:
    print("Not a Palindrome")