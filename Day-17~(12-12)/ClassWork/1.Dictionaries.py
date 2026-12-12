print('''
Dictionary Characteristics
1.Ordered Collections
''')

details = {"name":"Ganesh", "age":23, "course":"Python"}
print(details)
print()

print('''Dictionary Keys are Unique.
If Dictionary contains multiple items with same, in this case that key is updates with last defined value.
''')
details = {"name":"Ganesh", "course":"Python", "age":23, "course":"Java"}
print(details)
print()

print('''Mutable Data Types can't be used as Keys''')
details = {"name":"Ganesh", "course":"Python", "age":23, "course":"Java"}
print(details)
print()

print("Access Dictionary value through the Keys.")
details = {"name":"Ganesh", "course":"Python", "age":23, "course":"Java"}
print(details['name'])
print(details['age'])
print(details['course'])
#print(details['course2'])  ---- Error because the Key not Exsisted in Dictionary
print()

print('''Mutable
Update Dictionary Values and Item Assignment
''')
details = {"name":"Ganesh", "course":"Python", "age":23, "course":"Java"}
details["name"] = "Ala"
print(details)
details["course"] = "SQL"
print(details)
print()

print("Item Assignment")
details = {"name":"Ganesh", "course":"Python", "age":23, "course":"Java"}
details["location"] = "India"
details["age"] += 1
print(details)
details["age"] = details["age"] + 1
print(details)