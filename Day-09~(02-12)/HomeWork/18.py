print('''18. Positive, Negative, or Zero
Read a number and identify whether it is positive, negative, or zero.
Test Case 1
Input: Number: 12
Output: Positive number
Test Case 2
Input: Number: -5
Output: Negative number ''')
print()

number = int(input("Enter a Number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")