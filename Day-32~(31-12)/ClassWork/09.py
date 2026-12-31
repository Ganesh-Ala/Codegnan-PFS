'''
return two dices combinations if sum of dices value is odd
'''

res = [(x,y) for x in range(1, 7) for y in range(1, 7) if (x+y)%2]
print(res)