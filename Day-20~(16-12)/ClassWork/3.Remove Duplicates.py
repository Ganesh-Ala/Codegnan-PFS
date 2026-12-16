print("Remove Duplicates from List")

l = [1, 5, 6, 4, 3, 2, 1, 5, 6, 99, 15, 520, 50]
print(list(set(l)))

print("Remove Duplicates without Changing the Order")

l = [1, 5, 6, 4, 3, 2, 1, 5, 6, 99, 15, 520, 505]
res = [ ]
for i in l:
    if i not in res:
        res.append(i)
print(res)