print('''
4. Mobile Number Validation
Accept a mobile number as a string. It must contain exactly 10 characters, contain only digits, and start with 6, 7, 8 or 9.
''')
print()

mobile_number = input("Enter Your Mobile Number: ")
if len(mobile_number) == 10 and mobile_number.isdigit() and mobile_number[0] in "6789":
    print("Your Mobile Number is Valid")
else:
    print("Number is InValid")