
print('''
3. Password Strength Checker
Accept a password. It must have at least 8 characters,
at least one digit, at least one alphabet, and no spaces.
''')

print()

password = input("Enter Your Password: ")

has_alphabet = False
has_digit = False

for char in password:

    if char.isalpha():
        has_alphabet = True

    if char.isdigit():
        has_digit = True

if (len(password) >= 8 and
    has_alphabet and
    has_digit and
    " " not in password):

    print("Strong Password")

else:
    print("Weak Password")
