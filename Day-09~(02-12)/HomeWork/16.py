print('''16. Student Bus Pass
A college gives a student bus pass to students aged 18 or below. Check eligibility.
Test Case 1
Input: Age: 17
Output: Eligible for student bus pass
Test Case 2
Input: Age: 21
Output: Not eligible for student bus pass  ''')
print()

age = int(input("Enter Your Age: "))
if age <= 18:
    print("Eligible for student bus pass")
else:
    print("Not eligible for student bus pass")