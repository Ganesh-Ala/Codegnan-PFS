print('''8. Even or Odd
Read a number and check whether it is even or odd.
Test Case 1
Input: Number: 24
Output: Even number
Test Case 2
Input: Number: 17
Output: Odd number ''')
print()

num = int(input("Enter a Number: "))
if num % 2 == 0:
    print("Even Number")
else: 
    print("Odd Number")