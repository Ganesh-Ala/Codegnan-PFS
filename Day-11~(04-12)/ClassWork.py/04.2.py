print("print +ve Even, +Odd, -ve Even and -ve Odd using Nested If")

number = int(input("Enter a Number: "))
if number >= 0:
    if number % 2 == 0:
        print("+ve Even")
    else:
        print("+ve Odd")
else:
    if number % 2 == 0:
        print("-ve Even")
    else:
        print("-ve Odd")