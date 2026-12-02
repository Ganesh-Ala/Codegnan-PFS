print('''9. Discounted Price (Subtraction)
Given the original price and discount amount, calculate the final price.
Test Case 1
Input:
1000\n200

Output:
Final price = 800
Test Case 2
Input:
2500\n450

Output:
Final price = 2050  ''')
print()

original_price = int(input("Enter Original Price: "))
discount_amount = int(input("Enter Discount Amount: "))
final_price = original_price - discount_amount
print("Final price =", final_price)