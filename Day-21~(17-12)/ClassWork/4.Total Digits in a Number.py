print("Count Total Digits in a Number.")
print()

n = int(input("Enter Few Numbers: "))
print(len(str(n)))
count = 0
while n != 0:
    last_digit = n % 10
    num = n // 10
    count = count + 1
print(count)