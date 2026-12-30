print('05.Remainder of Numbers Using Map.py')

def func(n):
    return n % 2

lst = list(map(int, input('Input: ').split()))

res = map(func, lst)

print(list(res))