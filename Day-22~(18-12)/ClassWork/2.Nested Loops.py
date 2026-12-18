print("Two Dice Combinations")
print()
for i in range(1, 7):
    for j in range(1, 7):
        print((i,j), end = " ")
    print()

print()
print("Two Dice Combinations 2")
print()

for i in range(6, 0, -1):
    for j in range(6, 0, -1):
        print((i,j), end = " ")
    print()