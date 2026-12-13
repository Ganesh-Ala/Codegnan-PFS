print('''16. Duplicate Character Checker
Accept a string and a character. 
Check whether the character occurs more than once using count(). 
Compare case-insensitively.
''')
print()

string = input("Enter a String: ").lower()
char = input("Enter a Character: ").lower()

if string.count(char) > 1:
    print("Repeated Character")
else:
    print("Unique Character")