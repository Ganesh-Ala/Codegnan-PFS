print('''
Join(List of Words): It Joins all the List of Words with Seperator.
''')

words = ['The', 'Sky', 'is', 'Blue', 'and', 'Ocean', 'is', 'Blue']
print("".join(words))
print(" ".join(words))
print("-".join(words))
print("\n".join(words))
print()

all_names = "ram, syam, sanju, mani, karthik, mahi, siri"
print(all_names.replace(',', "\n"))
names = all_names.split(',')
print("\n".join(names))