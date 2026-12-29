print('Sum of n Natural Numbers')

def naturals_sum(n):

    if n == 0:
        return 0

    return n + naturals_sum(n - 1)


print(naturals_sum(0))
print(naturals_sum(1))
print(naturals_sum(5))