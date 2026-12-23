print("Check Wether the Number is Prime or Not")

a = int(input("Enter a number: "))

def prime(a):
    if a < 2:
        return "Not Prime"

    for i in range(2, int(a ** 0.5) + 1):
        if a % i == 0:
            return "Not Prime"

    return "Prime"

print(prime(a))