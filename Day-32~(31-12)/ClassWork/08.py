'''
return two dice combinations if any one dice face is 4


'''

res = [(x,y) for x in range(1, 7) for y in range(1, 7) if (x == 4 or y == 4)]
print(res)