print('Problem Name ?')

def func(n):
    return n % 2

lst = list(map(int, input('Input: ').split()))

res = map(func, lst)

print(list(res))