print('Finding nth Fibonacci Number using Recursion')

def fibonacci(n):

    # Base conditions
    if n == 0:
        return 1

    if n == 1:
        return 1

    # Recursive call
    return fibonacci(n - 1) + fibonacci(n - 2)


n = int(input('Enter the position: '))

if n < 0:
    print('Please enter a non-negative number.')
else:
    print('Fibonacci Number:', fibonacci(n))