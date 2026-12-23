
print('''4.With Parametre and With Return
Check wether the Number is Even or Odd''')

def even_or_odd(num:int)->str:
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
res = even_or_odd(10)
print(res)
print(even_or_odd(11))
print()


print("Adding Two Nums")

a = int(input())
b = int(input())

def add(a,b):
    c = a+b
    return c
    
d = add(a,b)
print(d)

print()

print("Division")
a = int(input())
b = int(input())

def div(a:int,b:int):
    if a != 0:
        return a / b
    else:
        return "Zero Not Possible"
    
d = div(a,b)
print(d)