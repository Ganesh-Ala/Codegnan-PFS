print('Convert all list of Numbers into, 1 if number is odd, else 0')

lst = list(map(int, input('Input: ').split()))
res = [1 if x % 2 else 0 for x in lst]
print(res)
