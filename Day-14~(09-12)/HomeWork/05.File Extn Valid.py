print('''
5. File Extension Validator
Accept a filename. 
Classify .pdf as PDF File, 
.jpg or .png as Image File, 
.txt as Text File, 
and any other extension as Unknown File Type.
''')
print()

filename = input("Enter the Filename: ")
if filename.endswith(".pdf"):
    print("PDF File")
elif filename.endswith(".jpg") or filename.endswith(".png"):
    print("Image File")
elif filename.endswith(".txt"):
    print("Text File")
else:
    print("UnKnown File Type")