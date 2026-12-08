print('''
Sub-String - Index Finding.
index(sub_str): Returns the First Occurance sub_string index position if exists, otherwise,ValueError
find(sub_str): Returns the First Occurance sub_string index position if exists, otherwise,-1
''')

s = "The Sky is Blue and Ocean is Blue"
print(s.index("e"))
print(s.index("is"))
#print(s.index("z"))    #Types of Errors are Important to Remember
print()

s = "The Sky is Blue and Ocean is Blue"
print(s.find("e", 5)) #Checks from 5th Index
print(s.index("is", 10))
print(s.index("e", -1)) #Checks from End to Start
print()