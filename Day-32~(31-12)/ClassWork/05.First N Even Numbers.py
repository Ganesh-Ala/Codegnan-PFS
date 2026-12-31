print('Print First n Even Numbers')

n = int(input('Input: '))

res = [x for x in range(2 * n) if x % 2 == 0]
print(res)


res = [x for x in range(n + n) if x % 2 == 0]
print(res)
