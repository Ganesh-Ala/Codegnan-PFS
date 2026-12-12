print('''
Accessing Values:
- Get(Key, Default): Returns the Values If key exists, otherwise It Returns Default Value.
Get Keys, Values and Items:
- keys(): Returns the List of Dictionary Keys
- values(): Returns the list of Dictionary Values
- items(): Returns the List of Tuple Key-Value Pairs
''')
print()

details = {"name":"Ganesh", "course":"Python", "age":23}
print(details.get("name"))
print(details.get("course1", "Java"))
print(details.get("location"))
print(details.get("location", "India"))
print()

print("Keys")
print(details.keys())

print("Values")
print(details.values())

print("Items")
print(details.items())
print()

print("Dictionary Reference")
details = {"name":"Ganesh", "course":"Python", "age":23}
details["Branch"] = 4
print(details)
details["City"] = "HYD"
print(details)
print()

print('''Items Adding Method
Update(new_dict): The Old_Dictionary items Update with New Dictionary Items
''')
details = {"name":"Ganesh", "course":"Python", "age":23}
details.update({'location':"India", 'course':'DA'})
print(details)
print()

print('''Item Removing Method
pop(key): Returns the Value and remove the Specified Key Item
popitem(): Returns and Remove Last Item
clear(): Removes All the Items from Dictionary
''')
details = {"name":"Ganesh", "course":"Python", "age":23}
print(details)

print("Pop() - Key: ")
details.pop('age')
print(details)

print("Pop() - Item: ")
details.pop('course')
print(details)

print("Clear(): ")
details.clear()
print(details)

details = {"name":"Ganesh", "course":"Python", "age":23}
print(details.popitem())

print("Complete All the HomeWork Tasks")