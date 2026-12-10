print('''
3. Password Strength Checker
Accept a password. It must have at least 8 characters, at least one digit, at least one alphabet, and no spaces. 
Use string methods and conditions. 
A loop may be used to check character types.
''')
print()

password = input("Enter Your Password: ")

if (len(password) >= 8 and
    password.isalnum() and
    not password.isalpha() and
    not password.isnumeric()):
    print("Password is Valid") 
else:
    print("Invalid Password")