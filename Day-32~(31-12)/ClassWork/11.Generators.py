print('Generators in Python')

def value(n):
    n = n + 1
    yield n
    n = n + 2
    yield n
    n = n + 3
    yield n

obj = value(10)
print(obj)

print(next(obj))        #  yield 1

print(next(obj))        #  yield 2

print(next(obj))        #  yield 3

#print(next(obj))   --  StopIteration Error