print("Check wether the Number is Prime or Not")
print()

num = int(input("Enter a Number: "))
for i in range(2, (num // 2) + 1):
    if num % i == 0:
        print(f"{num} is not a Prime Number.")
        break
else:
    print(f"{num} is a Prime Number.")

print()

print("Check wether the Number is Prime or Not")
if num < 2:
    print(f"{num} is not a Prime Number.")
else:
    for i in range(2, (num // 2) + 1):
        if num % i == 0:
            print(f"{num} is not a Prime Number.")
            break
    else:
        print(f"{num} is a Prime Number.")