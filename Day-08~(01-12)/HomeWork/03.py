print('''3. Remaining Money (Subtraction)
Given the available money and the price of a bag, calculate the remaining money.
Test Case 1
Input:
500\n320

Output:
Remaining money = 180
Test Case 2
Input:
1000\n675

Output:
Remaining money = 325''')
print()

available_money = int(input("Enter Available Amount: "))
bag_price = int(input("Enter Price of Bag: "))
remaining_money = available_money - bag_price
print("Remaining Money =",remaining_money)