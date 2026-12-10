print('''
Built-in Functions:
len(), min(), max(), sum()
''')
print()

lst = [20, 304, 34, 65, 35]
print(len(lst), min(lst), max(lst), sum(lst))
print()

print("Maximun Element")
lst = [1, 2, 4, 5, 3]
print(max(lst))
print()

print("Find 2nd Maximum and 2nd Minimum Element")
lst = [1, 2, 4, 5, 3]
print("Before Sorting: ", lst)
lst.sort()
print("After Sorting: ", lst)
print(len(lst))
print("Second Minimum: ",  lst[1])
print("Second Maximum: ", lst[3])
print()

print("Reading List of integer from user")
lest = list(map(int, input().split(",")))
print(type(lest), lest)