print('Find +ve or -ve or Zero')

n = int(input('Input: '))
s = lambda n: '+ve' if n > 0 else ('Zero' if n == 0 else '-ve')
print(s(n))