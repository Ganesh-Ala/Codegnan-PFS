print('1 to n numbers')

def generate(n):
    if n == 0:      #base condition
        return

    print(n, end = ' ')
    generate(n - 1)     #recursion call block

generate(5)

print()

print('1 to n numbers')

def generate2(n):
    if n == 5:
        return

    print(n, end= ' ')
    generate2(n)

generate2(5)