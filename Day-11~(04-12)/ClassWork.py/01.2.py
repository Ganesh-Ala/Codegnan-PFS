print("Sir's Method")

number = int(input("Enter a Number: "))

if number >= 0 and number % 2 == 0:
    print("Positive Even")
elif number > 0:
    print("Postive Odd")
elif number % 2 == 0:
    print("Negative Even")
else:
    print("Negative Odd")