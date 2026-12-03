print("Grocery Delivery")
order_value = int(input("Enter Value of Your Order: "))
if order_value > 500:
    print("Free Delivery")
elif order_value < 500:
    less_500 = (int(input("How much was Your Order Value: ")))
    charge = 30
    total = less_500 + charge
    print("You Total Bill after Delivery Charge Applied: ", total)
else:
    print("Invalid")