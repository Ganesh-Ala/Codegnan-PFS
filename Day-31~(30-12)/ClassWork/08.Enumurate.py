print('Enumurate(Iterable): Returns list of Tuples with index and element')

l = 10, 20, 30, 40, 50
print(list(enumerate(l)))

print()

l = 10, 20, 30, 40, 50

for index, value in enumerate(l):
    print(index, '-', value)