print("Patterns of * ")
n = 5
for i in range(n):
    for j in range(n):
        print("*", end = " ")
    print()

print()

print("Patterns of  1")
n = 5
for i in range(n):
    for j in range(n):
        print("1", end = " ")
    print()

print()

print("Name ?")
n = 5
k = 1
for i in range(n):
    for j in range(n):
        print(k, end = "\t")
        k += 1
    print()

print()

print("Name ?")
n = 5
k = n ** 2
for i in range(n):
    for j in range(n):
        print(k, end = "\t")
        k -= 1
    print()

print()


n = 5

for i in range(n):
    for j in range(n):
        print(j + 1, end = " ")
    print()

print()

n = 5

for i in range(n):
    for j in range(n):
        if (i+j) % 2 == 0:
            print(0, end = " ")
        else:
            print(1, end = " ")
    print()