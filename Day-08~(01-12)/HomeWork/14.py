print('''14. Swap Two Numbers (Arithmetic)
Swap two numbers without using a third variable.
Test Case 1
Input:
10\n20

Output:
After swapping:\na = 20\nb = 10
Test Case 2
Input:
45\n90

Output:
After swapping:\na = 90\nb = 45 ''')
print()

a = int(input("Enter a Number to Swap: "))
b = int(input("Enter a Number to Swap: "))
a,b = b,a
print(a,b)