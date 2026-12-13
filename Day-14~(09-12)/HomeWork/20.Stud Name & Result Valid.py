print('''
20. Student Result and Name Validation
Accept a student name and marks. 
Name must contain only alphabets and have at least 3 characters. 
Marks must be 0–100. 
For valid input: 
75 and above = Distinction; 
60–74 = First Class; 
40–59 = Pass; 
below 40 = Fail. 
Validate the name and marks before displaying the result.
''')
print()


name = input("Enter Student Name: ").strip()
marks = int(input("Enter Marks: "))

if not name.isalpha() or len(name) < 3:
    print("Invalid Name")

elif marks < 0 or marks > 100:
    print("Invalid Marks")

else:
    print("Valid Name")

    if marks >= 75:
        print("Distinction")
    elif 60 <= marks <= 74:
        print("First Class")
    elif 40 <= marks <= 59:
        print("Pass")
    else:
        print("Fail")