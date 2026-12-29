print('Finding Factorial of a Number.')

def fact(n):
    if n == 1 or n == 0:        #base condition
        return 1

    return n * fact(n-1)

print(fact(1))      #small problem
print(fact(5))      #big problem