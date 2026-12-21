print('''
1. Print Numbers in Reverse Order
Accept an integer N and print all numbers from N to 1 using a loop.
Explanation: Start from N and decrease the value by 1 in each iteration until it reaches
''')
print()

num = int(input("Enter a Number: "))

for i in range (num):
    print(num - i, end = " ")