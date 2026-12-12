cart = {
    'apple': 50, 'pen': 10, 'pencil': 5,
    'book': 50, 'bingo': 20, 'thumbsup': 25
}
print(cart)

n = int(input("Total How Many Products: "))
total = 0
for i in range(n):
    p = input("Enter the Name of product: ")
    q = int(input("Enter the Quantity of Product: "))

    if p in cart:
        price = cart[p] * q
        print(price)
        total = total + price
    else:
        print("Product Not Available")

print(total)