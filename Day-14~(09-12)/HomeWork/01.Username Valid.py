print('''
1. Username Validation
Accept a username and validate: (a) minimum 5 characters, (b) only alphabets and digits, and (c) starts with an alphabet.
''')
print()

username = input("Enter UserName: ")
if len(username) >= 5 and username.isalnum() and username[0].isalpha():
    print("Yes Valide")
else:
    print("Invalid")