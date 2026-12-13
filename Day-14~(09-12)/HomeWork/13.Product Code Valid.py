print('''13. Product Code Validation
Accept a product code. 
It must start with 'PRD', contain only alphabets and digits, and have exactly 8 characters.
''')
print()

code = input("Enter a Code: ").strip()
if code.startswith("PRD") and code.isalnum() and len(code) == 8:
    print("Valid Code")
else:
    print("Wrong Input")