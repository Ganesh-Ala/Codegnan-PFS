print('''11. Student Name Verification
Accept a student's name. 
Remove leading/trailing spaces, 
then check that it contains only alphabets and 
has at least 3 characters.
''')
print()

name = input("Enter Student Name: ").strip()

if name.isalpha() and len(name) >= 3:
    print("Valid Name")
else:
    print("InValid Name")