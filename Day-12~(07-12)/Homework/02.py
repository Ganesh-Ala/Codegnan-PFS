print("print what are the Vowels present in the Input and What are not also")

text = input("Enter a Word: ")
vowels = "aeiou"
for i in vowels:
    if i in text:
        print(i, "Present.")
    else:
        print(i, "Abseent")