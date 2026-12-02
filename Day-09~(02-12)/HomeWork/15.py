print('''15. Student Grade
For marks out of 100: 90 and above = A, 75–89 = B, 50–74 = C, below 50 = D.
Test Case 1
Input: Marks: 92
Output: Grade A
Test Case 2
Input: Marks: 68
Output: Grade C  ''')
print()

marks = int(input("Enter Your Marks: "))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Grade D")