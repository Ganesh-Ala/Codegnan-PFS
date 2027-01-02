print('Generate 1 to n Numbers using Generator')


def generate_numbers(n):
    for number in range(1, n + 1):
        yield number

n = int(input('Enter n: '))

for number in generate_numbers(n):
    print(number)
