print('''17. Quotient and Remainder (// and %)
Given two numbers, display the floor quotient and remainder.
Test Case 1
Input:
17\n5

Output:
Quotient = 3\nRemainder = 2
Test Case 2
Input:
29\n4

Output:
Quotient = 7\nRemainder = 1  ''')
print()

num1 = int(input("Enter a Number: "))
num2 = int(input("Enter a Number: "))
quotient = num1 // num2
remainder = num1 % num2
print(f'''Quotient = {quotient}
Remainder = {remainder}''')