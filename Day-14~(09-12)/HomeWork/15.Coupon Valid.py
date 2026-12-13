
print('''
15. Shopping Coupon Validator
SAVE10 gives 10% off.
SAVE20 gives 20% off only when the amount is above ₹5000.
Any other coupon or an ineligible SAVE20 is invalid.
Display the final amount when valid.
''')

print()

amount = float(input("Enter Your Purchased Amount: "))
code = input("Enter Your Coupon Code: ").strip().upper()

if code == "SAVE10":
    discount = amount * 10 / 100
    final_amount = amount - discount
    print("Discount:", discount)
    print("Final Amount:", final_amount)

elif code == "SAVE20" and amount > 5000:
    discount = amount * 20 / 100
    final_amount = amount - discount
    print("Discount:", discount)
    print("Final Amount:", final_amount)

else:
    print("Invalid Coupon")
