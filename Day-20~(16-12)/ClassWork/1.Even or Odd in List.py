#nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
nums = list(map(int, input("Enter Few Numbers: ").split()))
evens = []
odds = []
for i in nums:
    if i % 2 == 0:
        evens.append(i)
    else:
        odds.append(i)
print(odds)
print(evens)