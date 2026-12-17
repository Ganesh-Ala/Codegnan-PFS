print("Sum of Digits in a Number.")
print()

n = int(input("Enter Few Numbers to Sum: "))
total = 0
while n > 0:
    digit = n % 10
    total = total + digit
    n = n // 10

print("Sum of Digits:", total)