print('''1. Choose Food Based on Wallet Amount
A boy goes to a hotel. If his wallet amount is greater than or equal to the biryani price, he buys biryani; otherwise, he buys tiffin.
Test Case 1
Input: Wallet: 250, Biryani price: 180
Output: You can eat biryani
Test Case 2
Input: Wallet: 80, Biryani price: 180
Output: You can eat tiffin ''')
print()

wallet = int(input("Enter Your having Amount: "))
price = int(input("Enter Price of Biryani: "))
if wallet >= price:
    print("You can eat biryani")
else:
    print("You can eat tiffin")