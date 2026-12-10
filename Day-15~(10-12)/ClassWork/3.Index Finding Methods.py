print('''
index finding methods:
index(): Returns the Index of First Occurance element, Otherwise ValueError
''')
print()

lst = [10, 20, 30, 1, 2, 3, 20]
ind = lst.index(20)
print(ind)
print(lst.index(20, 3))  #Starts checking from 3rd Position
#print(lst.index(100)) - Intentional Error
print()

print("Count Frequence of Element")
#count(): Returns the Total Occurance of element in list
lst= [1, 2, 4, 4, 4, 3, 2]
print(lst.count(4))
print(lst.count(100))
print(lst.count(2))