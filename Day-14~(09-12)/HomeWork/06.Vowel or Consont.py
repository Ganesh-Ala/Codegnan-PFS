print('''
6. Vowel or Consonant Checker
Accept a single character.
First validate that it is an alphabet, 
then identify whether it is a vowel or consonant. 
Ignore letter case.
''')
print()

letter = input("Enter a Letter: ")
if len(letter) == 1 and letter.isalpha() and letter.lower() in "aeiou":
    print("Vowel")
else:
    print("Consonent")