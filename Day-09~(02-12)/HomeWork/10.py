print('''10. Discount Eligibility
A shop gives a discount when the bill is ₹1000 or more. Display whether the customer gets a discount.
Test Case 1
Input: Bill: 1500
Output: Discount applicable
Test Case 2
Input: Bill: 750
Output: No discount ''')
print()

bill = int(input("Enter Your Bill Amount: "))
if bill >= 1000:
    print("Discount applicable")
else:
    print("No discount")