print('''Order Placed Customer ids''')
customer_ids = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
orders = {'01': 1, '02': 3, '03':5, '04':1}
#I want Order Placed Customer ids
print(orders.values())
oids = set(orders.values())
print(oids)
#Return the Customer ids who didn't placed order
print(customer_ids - oids)