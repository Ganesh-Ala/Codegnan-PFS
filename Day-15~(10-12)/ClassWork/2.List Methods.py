print("Append")
lst = [1, 2, 3]
lst.append(100)
print(lst)
lst.append([10, 20, 30])
print(lst)
print()

print("Insert")
lst.insert(0, 20)
print(lst)
lst.insert(10, 300)
print(lst)
lst.insert(9, 400)
print(lst)
print()

print("Extend")
lst.extend(["a", "b", "c"])
print(lst)
print()

print("Element Removing Methods")
#Remove(): Removes the First Occurance of specified element from list, otherwise ```ValueError```
#Pop(): Removes and returns the specified position element from list, otherwise by default it removes the last element
lst = [1, 2, 3, 4, 2]
lst.remove(2)
print(lst)
#lst.remove(100)  - Intentional Error
print(lst)
print()

print("Pop")
lst = [1, 2, 3, 4, 2]
val = lst.pop(0)
print(val, lst)
print(lst.pop(), lst)
#print(lst.pop(10))
print()

empty = []
val = empty.pop()
#print(val) - Intentional Error
print()