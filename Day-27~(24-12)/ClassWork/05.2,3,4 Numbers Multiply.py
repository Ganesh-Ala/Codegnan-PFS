print("Multiply 4 Numbers")

#a, b, c, d = map(int, input().split())

a = 2
b = 2
c = 2
d = 2

def multiply(p, q, r = 1, s = 1):
    return p * q * r * s

print(multiply(a, b))
print(multiply(a, b, c))
print(multiply(a, b, c, d))

