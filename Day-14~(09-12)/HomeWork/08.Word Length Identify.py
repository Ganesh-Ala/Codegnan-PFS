print('''8. Word Length Classification
Accept a word and classify it: fewer than 5 characters = Short Word; 5 to 8 = Medium Word; more than 8 = Long Word.
''')
print()

word = input("Enter a Word: ")
if len(word) < 5:
    print("Short Word")
elif 5 <= len(word) <= 8:
    print("Medium Word")
else:
    print("Long Word")