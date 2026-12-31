print('Print First n Odd Numbers')

n = int(input('Input: '))

for i in range(n+1):
    if i % 2 != 0:
        print(i)

lst = list(map(int, input('Input: ').split()))
res = [x for x in lst if x%2]
print(res)