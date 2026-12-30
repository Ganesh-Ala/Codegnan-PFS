print('Square of a Given List')

lst = list(map(int, input('Input: ').split()))

square = lambda lst: lst ** 2
res = map(square, lst)

print(res)
print(list(res))