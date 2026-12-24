print("Nested-If")

number = int(input("Enter a Numebr: "))

if number >= 0:
    print("Positive")
    if number > 0:
        print(number)
    else: 
        print("Zero")
else:
    print("Negative")