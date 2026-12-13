print('''
18. Sentence Classification
Accept a sentence. 
Remove leading/trailing spaces, split it into words, and 
classify: 
1 word = Single Word; 
2–5 = Short Sentence; 
6–10 = Medium Sentence; 
more than 10 = Long Sentence. 
Handle an empty sentence.
''')
print()

sentence = input("Enter a Sentence: ").strip().split()

if len(sentence) == 0:
    print("Empty Sentence")
elif len(sentence) == 1:
    print("Single Word")
elif 2 <= len(sentence) <= 5:
    print("Short Sentence")
elif 6 <= len(sentence) <= 10:
    print("Medium Sentence")
elif len(sentence) > 10:
    print("Long Sentence")
else:
    print("Empty Sentence")