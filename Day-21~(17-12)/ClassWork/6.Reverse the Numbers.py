num = int(input("Enter Few Numbers: "))
rev = 0
while num != 0:
    last_digit = num % 10
    num = num // 10
    rev = rev * 10 + last_digit
print(rev)
print(num)

#Home Work -- Code Same Problem with -ve Output (-325 as Input)