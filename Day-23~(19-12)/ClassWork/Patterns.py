n = 5

for i in range(n):
    for j in range(n):
        if i % 2 == 0:
            print("+", end = " ")
        else:
            print("-", end = " ")
    print()

print()


#Lower Right Angle Trinage
n = 5

for i in range(n):
    for j in range(n):
        if i >= j:
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()

print()

#Upper Right Angle Trinage
n = 5

for i in range(n):
    for j in range(n):
        if i+j <= n-1:
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()

print()

#Hallow Square Pattern
n = 5

for i in range(n):
    for j in range(n):
        if i == 0 or j ==0 or i == n-1 or j == n-1:
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()

print()

#
n = 5

for i in range(n):
    for j in range(n):
        if j ==0 or i == n-1 or j == i:
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()

print()


#N
n = 5

for i in range(n):
    for j in range(n):
        if j ==0 or j == i or j == n-1:
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()

print()


#M
n = 5

for i in range(n):
    for j in range(n):
        if j == 0 or j == n - 1 or (i <= n // 2) and (i == j or i + j == n - 1):
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()

print()