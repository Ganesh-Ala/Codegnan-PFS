print("Check Wether the Numebr is +ve Even, +ve Odd, -Even and -Odd")

num = int(input("Enter any Numebr: "))

if num > 0 and num % 2 == 0:
    print("Positive Even")
elif num > 0 and num % 2 == 1:
    print("Postive Odd")
elif num < 0 and num % 2 == 0:
    print("Negative Even")
else:
    print("Negative Odd")

print()
