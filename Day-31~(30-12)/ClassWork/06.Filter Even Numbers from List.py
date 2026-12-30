print('Find Even Numbers from List of Numbers')

lst = list(map(int, input('Input: ').split()))

res = list(filter(lambda n: n if n % 2 == 0 else None, lst))

print(res)