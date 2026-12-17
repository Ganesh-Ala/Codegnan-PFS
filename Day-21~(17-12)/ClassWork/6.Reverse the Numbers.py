num = int(input("Enter Few Numbers: "))
rev = 0
while num != 0:
    last_digit = num % 10
    num = num // 10
    rev = rev * 10 + last_digit
print(rev)
print(num)

#Home Work -- Code Same Problem with -ve Output (-325 as Input)

number = int(input("Enter a negative number: "))
reverse = 0

if number < 0:
    sign = -1
    number = -number
else:
    sign = 1

while number != 0:
    last_digit = number % 10
    number = number // 10
    reverse = reverse * 10 + last_digit

reverse = reverse * sign

print(reverse)