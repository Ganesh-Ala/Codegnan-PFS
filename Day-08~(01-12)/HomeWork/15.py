print('''15. Total Bill (Addition & Multiplication)
Input rice quantity and price, and oil quantity and price. Calculate the total bill.
Test Case 1
Input:
2\n50\n3\n100

Output:
Total bill = 400
Test Case 2
Input:
5\n60\n2\n150

Output:
Total bill = 600 ''')
print()

rice_price = int(input("Enter price of the Rice bag: "))
rice_quantity = int(input("Enter Quantity of Rice: "))

oil_price = int(input("Enter price of the Oil bag: "))
oil_quantity = int(input("Enter Quantity of Oil: "))
total = rice_price*rice_quantity + oil_price*oil_quantity
print("Total bill =", total)