print('''2. Price of Notebooks (Multiplication)
One notebook costs ₹40. Calculate the total price for the given number of notebooks.
Test Case 1
Input:
5

Output:
Total price = 200
Test Case 2
Input:
12

Output:
Total price = 480''')
print()

one_notebook_cost = 40
bought = int(input("Enter How Many Books You Bought: "))
total = one_notebook_cost * bought
print("Total Price = ", total)