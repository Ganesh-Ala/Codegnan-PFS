print('''2. Check Exam Result
If a student's marks are 35 or above, display Pass; otherwise, display Fail.
Test Case 1
Input: Marks: 67
Output: Pass
Test Case 2
Input: Marks: 28
Output: Fail  ''')
print()

marks = int(input("Enter Your Marks: "))
if marks >= 35:
    print("Pass")
else:
    print("Fail")