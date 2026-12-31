'''
return the 1 if sum of dice is odd else 0
'''

res = [1 if (x+y) % 2 else 0 for x in range(1, 7) for y in range(1, 7)]
print(res)