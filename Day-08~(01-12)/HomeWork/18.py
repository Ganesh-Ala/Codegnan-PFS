print('''18. Electricity Bill (Multiplication)
One electricity unit costs ₹8. Calculate the bill for the given units.
Test Case 1
Input:
100

Output:
Bill = 800
Test Case 2
Input:
250

Output:
Bill = 2000 ''')
print()

unit_cost = 8
used_units = int(input("Enter Your Units: "))
bill = unit_cost * used_units
print("Bill =", bill)