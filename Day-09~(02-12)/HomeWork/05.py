print('''5. Free Delivery
An online store gives free delivery for orders of ₹500 or more. Display whether delivery is free or charged.
Test Case 1
Input: Order amount: 650
Output: Free delivery
Test Case 2
Input: Order amount: 320
Output: Delivery charges apply  ''')
print()

cost_of_order = int(input("Enter the Cost of Order: "))
if cost_of_order >= 500:
    print("Free Delivery")
else:
    print("Delivery charges apply")