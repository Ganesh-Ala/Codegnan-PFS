l = [1, 2, 3, 1, 2, 'hello', 10.25]
print(l)
print(l[0])
print(l[-1])
print(l[6])
print(l[10])   - #Intentionally raises an IndexError
print()


print(l[-6:3])
print(l[4:-1:-1])
print(l[10::-1])
print(l[-100:])
