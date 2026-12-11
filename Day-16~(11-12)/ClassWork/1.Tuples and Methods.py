print('''Tuple Characteristics
Ordered Collection''')

t = (1, 2, 'hi', 'hello', 9.0, 1, 2)
print(t)
print()

print("Indexing and Slicing")
t = (1, 2, 'hi', 'hello', 9.0, 1, 2)
print(t[-2])
print(t[3])
print(t[:-4:-1])
print(t[-5:-2:-1])
print()

print("Immutable")
t = (1, 2, 'hi', 'hello', [10, 20, 30, 40], 9.0, 1, 2)
print(t[4])
#t[4] = t.append(100)
print(t)
print()

print("Empty Tuple Representation")
t1 = ()
t2 = tuple()
print(type(t1), type(t2))
print()

print("Single Element Representation")
l1 = [0]
t1 = (0)
t2 = (0,)
print(type(l1), type(t1), type(t2))
print()

print("Tuple Packing and UnPacking")
student = 'ganesh', 20, 98.0    #Packing
print(student)  #Packing

name, age, score = student  #UnPacking
print(name)
print(age)
print(score)
print()

print("Concatination and Repeatition in Tuples")
t1 = (1, 2, 3)  
t2 = (4, 5, 6)
t = t1 + t2     #Concatination
print(t)
print(t * 3)    #Repeatition
print()

print("Tuple Methods")
print("Index() and Count()")

t = (1, 2, 3, 4, 5, 6, 2, 2, 4, 5)
print(t.index(2))
print(t.count(2))
