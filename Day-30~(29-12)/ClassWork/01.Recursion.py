print('n to 1 numbers')

def generate(n):
    if n == 0:
        return

    print(n, end=' ')
    generate(n - 1)

generate(5)

print()

print('1 to n numbers')

def generate2(n):
    if n == 0:
        return

    generate2(n - 1)
    print(n, end=' ')

generate2(5)