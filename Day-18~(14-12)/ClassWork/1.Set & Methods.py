print("Set and Methods")
#UnOrdered Collection
#Elements are Unique
s = {52, 46, 78, 96, 45, 15, 4, 9, 'Hello'}
print(s)
#print(s[:5])   --Doesn't Support Indexing
print()

print("List in Set")
#s = {52, 46, 78, 96, 45, 15, 4, 9, 'Hello', [1, 2, 3]}
#print(s)
print()

s = (52, 46, 78, 96, 45, 15, 4, 9, 'Hello')
print(s)
print()

print('''Methods:
1.Elements Adding:
    - add(): Adds specified Element to Set, If it is not Exists, Otherwise Nothing
    - update(): Adds all new_set elements to set
2.Elements Removing:
    - remove(): Removes the Specified element from set if element is exists, Otherwise KEYERROR
    - discard(): Removes the Specified element from set if element is exists, Otherwise Nothing
    - pop(): Removes the Random Element from the Set
3.Operations:
    - union(): Returns all the elements from set and other sets
    - intersection(): Returns the common elements between set and other sets
    - difference(): Returns the Set elements which is not exists in other sets
    - symmetric_difference(): Returns Non-Common elements between Set and Otherset
    ''')
print()

print("Methods: ")
print("Adding, Updating")
s = {1, 3, 5, 7, 9, 2}
print(s)
s.add(14)
print(s)
s.update({6, 8, 10})
print(s)
print()

print("Removing Elements")
s = {12, 24, 48, 60, 84, 6, 49, 72}
print(s)
s.remove(72)
#s.remove(2) -- Error Raises Here
print(s)
print()

print("Discard")
s = {12, 24, 48, 60, 84, 6, 49, 72}
print(s)
s.discard(48)
print(s)
print()

print("pop")
s = {12, 24, 48, 60, 84, 6, 49, 72}
print(s)
s.pop()
print(s)
print()

print("Clear")
s = {12, 24, 48, 60, 84, 6, 49, 72}
print(s)
s.clear()
print(s)
print()

print("Empty Set Type")
s1 = {}
s2 = set()
print(type(s1), type(s2))
print()
