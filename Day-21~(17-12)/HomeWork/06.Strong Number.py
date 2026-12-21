print('''6. Check Strong Number
Accept a number and check whether it is a strong number. A strong number is equal to the sum of the factorials of its digits.
Explanation: Extract each digit, calculate its factorial using an inner loop, and add the factorials. Compare the final sum with the original number.
Input
Expected Output
145
Strong Number
123
Not a Strong Number
''')
print()

num = int(input("Enter a number: "))
original_num = num
digit_factorial_sum = 0

if num == 0:
    digit_factorial_sum = 1  # 0! = 1
else:
    while num > 0:
        digit = num % 10
        factorial = 1

        for i in range(1, digit + 1):
            factorial *= i

        digit_factorial_sum += factorial
        num //= 10

if digit_factorial_sum == original_num:
    print("Strong Number")
else:
    print("Not a Strong Number")
