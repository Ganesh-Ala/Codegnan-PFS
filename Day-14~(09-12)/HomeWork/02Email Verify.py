print('''
2. Email Validation
Accept an email address. It must contain '@', end with '.com', and contain no spaces.
''')
print()

email = input("Enter Your Email: ")
if "@" in email and email.endswith(".com") and " " not in email:
    print("Valid Email Address")
else:
    print("Invalid Mail")