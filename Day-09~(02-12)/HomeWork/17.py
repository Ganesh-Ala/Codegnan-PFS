print('''17. T-Shirt Size
Below 36 inches = Small, 36–40 inches = Medium, above 40 inches = Large.
Test Case 1
Input: Chest: 38
Output: Medium size
Test Case 2
Input: Chest: 42
Output: Large size ''')
print()

size = int(input("Enter Your Size: "))
if size < 36:
    print("Small size")
elif size <= 40:
    print("Medium size")
else:
    print("Large size")