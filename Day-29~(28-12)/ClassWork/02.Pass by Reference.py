print('Pass by Reference')

def counter(a):
    print('Before Operation: ', id(a))
    a.append(100)
    print('After Operation: ', id(a))

x = [1, 2, 3]
print('Outside Funtion: ', id(x))
counter(x)
print('Outside after Function Execution: ', id(x))
print(x)