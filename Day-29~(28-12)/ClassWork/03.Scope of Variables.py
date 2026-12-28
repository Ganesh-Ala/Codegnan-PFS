print('Scope of Variables')
# define 'x' variable in Global Scope and Local Scope, Try to Access in Local Scope

x = 10          #Global Scope
def outer(a):
    x = 20
    y = a + x       #Local Scope
    def inner(b):
        z = b + x + y   #Enclosed Scope
        return z
    y = y + inner(a)
    return y
res = outer(x)      
print(res)

print()

x = 10          #Global Scope
def outer(a):
    y = a + x       #Local Scope
    return y
res = outer(x)      
print(res)

print()

x = 10          #Global Scope
def outer(a):
    y = a + 1       #Local Scope
    return y
res = outer(x)      
print(res)