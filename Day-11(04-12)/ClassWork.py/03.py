number1 = int(input("Enter a Number: "))
number2 = int(input("Enter a Number: "))
number3 = int(input("Enter a Number: "))

if number1 < number2 < number3:
    print(number1, "is Minimum")
elif number2 < number3:
    print(number2, "is Minimum" )
elif number3 < number1:
    print(number3, "is minimum")
else:
    print("Three are Equal")