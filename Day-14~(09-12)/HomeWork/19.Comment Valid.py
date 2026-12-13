print('''
19. Comment Validation System
Accept a comment and remove leading/trailing spaces. 
If empty, display Empty Comment; 
fewer than 5 characters display Too Short; 
more than 100 characters display Too Long; 
otherwise display Comment Accepted.
''')
print()

comment = input("Enter Your Comment: ").strip()

if comment == "":
    print("Empty Comment")
elif len(comment) < 5:
    print("Too Short")
elif len(comment) > 100:
    print("Too Long")
else:
    print("Comment Accepted.")