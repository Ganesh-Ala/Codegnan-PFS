print('''14. Age Category
Below 13 = Child, 13 to 19 = Teenager, and 20 or above = Adult.
Test Case 1
Input: Age: 15
Output: Teenager
Test Case 2
Input: Age: 25
Output: Adult ''')
print()

age = int(input("Enter Your Age: "))
if age < 13:
    print("Child")
elif age <= 19:
    print("Teenager")
else:
    print("Adult")