print("Conditional Statements")
amount = int(input("Enter Your Budget: "))
biryani = 200
meals = 150
Tiffin = 100

if amount >= biryani:
    print("Have a Biryani")

elif amount >= meals:
    print("You can have Meals")

else:
    print("Go for Tiffin.")