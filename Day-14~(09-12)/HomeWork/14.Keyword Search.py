print('''14. Search Keyword Checker
Accept a sentence and a search keyword. 
Check whether the keyword exists in the sentence, ignoring uppercase/lowercase differences.
''')
print()

sentence = input("Enter Few KeyWords: ").strip().lower()
search = input("Enter any Word to search: ").strip().lower()
if not search:
    print("Please enter a search keyword")
elif search in sentence:
    print("Yes, Available", search)
else:
    print("Not Available")