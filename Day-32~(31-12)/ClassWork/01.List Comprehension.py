print('''List Comprehension:
SYNTAX:  [exp for iterator in iterable if condition]
''')
print()


print('List Comprehension')
print([x for x in range(1, 10)])

print('Set Comprehension')
print({x for x in range(1, 10)})

print('Dictionary Comprehension')
print({x:x**2 for x in range(1, 10)})


print('Tuple Comprehension')
print(tuple(x for x in range(1, 10)))

