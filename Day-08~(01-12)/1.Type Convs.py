print("Type Conversions")
print("Implecit Type Conversins")
num1 = 5
num2 = 6.5
nums = num1 + num2
print(nums)
print(type(num1), type(num2), type(nums))
print()

print("Explicit Type Conversions")
a = 10
b = 4
c = a/b
print(c)
print(int(c))
print(a//b)
print(int(2.99999999999999999))
print()

print("Interger Type Conversions")
num = 10
print(type(num), num)
print(float(num), type(float(num)))
print(str(num), type(str(num)))
print(bool(num), type(bool(num)))
# print(list(num)) -- This is a Type Error.
print()

print("Float Type Conversions")
fnumber = 23.5
print(type(fnumber), fnumber)
print(int(fnumber), type(int(fnumber)))
print(str(fnumber), type(str(fnumber)))
print(bool(fnumber), type(bool(fnumber)))
print()

print("String Type Conversions")
name = "4567"
print(type(name), name)
print(int(name))
print(float(name))
print(bool(name))
print(list(name))
print(tuple(name))
print(set(name))
print()

print("String Type Conversions 2")
name2 = "Ganesh"
print(type(name2), name2)
# print(int(name2)) --- Value Error
# print(float(name2))  --- Value Error
print(str(name2))
print(bool(name2))
print(list(name2))
print(tuple(name2))
print(set(name2))