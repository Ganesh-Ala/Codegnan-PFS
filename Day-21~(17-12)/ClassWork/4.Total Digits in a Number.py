print("Count Total Digits in a Number.")
print()

n = int(input("Enter a Number: "))
count = 0

while n != 0:
    n = n // 10
    count += 1

print("Total Digits:", count)