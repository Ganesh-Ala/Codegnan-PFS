print('''1. Cost of Pens (Multiplication)
One pen costs ₹5. Given the number of pens purchased, calculate the total cost.
Test Case 1
Input:
10

Output:
Total cost = 50
Test Case 2
Input:
25

Output:
Total cost = 125''')

one_pen_cost = 5
purchased = int(input("Enter How Many Pens You Bought: "))
total_cost = one_pen_cost * purchased
print("Total Cost is: ", total_cost)
