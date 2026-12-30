print('Find the Number is Even or Odd using lamda Function')

n = int(input('Input: '))

func = lambda n: 'even' if n % 2 == 0 else 'Odd'

print(func(n))