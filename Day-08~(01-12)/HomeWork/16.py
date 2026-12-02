print('''16. Power (Exponentiation)
Given a number and its exponent, calculate the result using **.
Test Case 1
Input:
2\n5

Output:
Result = 32
Test Case 2
Input:
3\n4

Output:
Result = 81 ''')
print()

base = int(input("Enter a Number: "))
exponent = int(input("Enter a Number: "))
result = base ** exponent
print("Result =", result)