# Python Arithmetic Operators Practice
# Day 06 - Codegnan
# Date: 28-11-2026

print("===== INTEGER OPERATIONS =====")

a = 20
b = 6

print("a =", a)
print("b =", b)

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Floor Division:", a // b)
print("Exponent:", a ** b)


print("\n===== DECIMAL OPERATIONS =====")

x = 12.5
y = 2.5

print("x =", x)
print("y =", y)

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Modulus:", x % y)
print("Floor Division:", x // y)
print("Exponent:", x ** y)


print("\n===== FRACTION OPERATIONS =====")

p = 1 / 2
q = 3 / 4

print("p =", p)
print("q =", q)

print("Addition:", p + q)
print("Subtraction:", p - q)
print("Multiplication:", p * q)
print("Division:", p / q)


print("\n===== ASSIGNMENT OPERATORS =====")

num = 10

print("Initial value:", num)

num += 5
print("After += 5:", num)

num -= 3
print("After -= 3:", num)

num *= 2
print("After *= 2:", num)

num /= 4
print("After /= 4:", num)

num %= 3
print("After %= 3:", num)


print("\n===== COMPARISON OPERATORS =====")

a = 10
b = 5

print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)


print("\n===== LOGICAL OPERATORS =====")

age = 22
salary = 25000

print("age >= 18 and salary >= 20000:",
      age >= 18 and salary >= 20000)

print("age >= 18 or salary >= 30000:",
      age >= 18 or salary >= 30000)

print("not(age >= 18):", not(age >= 18))


print("\n===== MEMBERSHIP OPERATORS =====")

numbers = [10, 20, 30, 40, 50]

print("20 in numbers:", 20 in numbers)
print("60 in numbers:", 60 in numbers)
print("60 not in numbers:", 60 not in numbers)


print("\n===== IDENTITY OPERATORS =====")

a = [1, 2, 3]
b = a
c = [1, 2, 3]

print("a is b:", a is b)
print("a is c:", a is c)
print("a == c:", a == c)


print("\n===== PRACTICE COMPLETED =====")