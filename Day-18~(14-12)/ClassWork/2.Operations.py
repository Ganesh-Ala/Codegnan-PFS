print("Set Operations")
a = {1, 2, 3, 4}
b = {5, 2, 3, 6}
c = {7, 2, 3, 8}
print(a.union(b, c))
print(a.intersection(b, c))
print(a.difference(b, c))
print(a.symmetric_difference(b))
print()


print(a | b | c)
print(a & b & c)
print(a - b - c)
print(a ^ b)
print()

print("With Update")
a = {1, 2, 3, 4}
b = {5, 2, 3, 6}
c = {7, 2, 3, 8}
a.intersection_update(b)
print(a)
print(a.difference_update(b))
print(a)
print(a.symmetric_difference_update(b))
print(a)
print()

print("Subset, Superset & DisJoint")
a = {1, 2, 3, 4}
print(a.issubset({1, 2, 3, 4, 5, 6}))
print(set().issubset({1, 2, 3, 4, 5, 6}))
print(a.issuperset({1, 2, 3, 4, 5, 6}))
print(set().isdisjoint({1, 2, 3, 4, 5, 6}))