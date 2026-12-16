print("GCD")
a = int(input("enter a number: "))
b = int(input("enter a number: "))
factors1 = set()                    #Finding "a" Factors
for i in range(1, a+1):
    if a % i == 0:
        factors1.add(i)

factors2 = set()                    #Finding "b" Factors
for i in range(1, b+1):
    if b % i == 0:
        factors2.add(i)

print(factors1, factors2)
print(factors1 & factors2)
print(max(factors1 & factors2))
print()
print()

print("Same Output but Less Code.")
a = int(input("enter a number: "))
b = int(input("enter a number: "))
factors = set()                    #Finding "a & b" Factors
for i in range(1, min(a,b)+1):
    if a % i == 0 and b % i == 0:
        factors.add(i)
print(factors)