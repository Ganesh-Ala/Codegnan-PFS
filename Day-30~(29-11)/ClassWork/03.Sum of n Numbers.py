print('Sum of n Natural Numbers')

def naturals_sum(n):

    if n == 1 or n == 0:
        return 1

    return n + naturals_sum(n-1)

print(naturals_sum(1))
print(naturals_sum(5))
