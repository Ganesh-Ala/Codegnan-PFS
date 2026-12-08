print('''
Splitting Strings into Sub-Strings
- split(sub_str): Splits the String into List of SubStrings, by Default it split at space
''')

s = "The Sky is Blue and Ocean is Blue"
print(s.split())
print(s.split("is"))
print(s.split("Blue"))
print(s.split("z")) #Not Works and No Error Raises