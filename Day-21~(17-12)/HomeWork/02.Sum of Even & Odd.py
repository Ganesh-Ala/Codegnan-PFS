print('''2. Sum of Even and Odd Numbers
Accept N and calculate the sum of even numbers and odd numbers separately between 1 and N.
Explanation: Use a loop to visit every number. Check divisibility by 2 and update the corresponding sum.
''')
print()

n = int(input("Enter N: "))

even_sum = 0
odd_sum = 0

for number in range(1, n+1):
    if number % 2 == 0:
        even_sum = even_sum + number
    else:
        odd_sum = odd_sum + number

print(f"Even Sum: {even_sum}, Odd Sum: {odd_sum}")