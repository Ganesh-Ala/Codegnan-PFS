print('''12. Employee Email Verification
Accept an employee email address. 
If it ends with '@company.com', has a non-empty username before '@', and contains no spaces, display Company Email. 
Otherwise, if it is a basic valid email ending in another domain, display Personal Email. 
Otherwise display Invalid Email.
''')
print()

email = input("Enter Your Mail: ").strip()

if " " in email:
    print("Invalid Entry")
elif email.endswith("@company.com") and email.split("@")[0] != "":
    print("Company Email")
elif email.endswith(("@gmail.com", "@outlook.com", "@yahoo.com"))  and email.split("@")[0] != "":
    print("Personal Email")
else:
    print("InValid Email")