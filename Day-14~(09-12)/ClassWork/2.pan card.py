pan = input("Enter Your PAN Number: ").upper().strip()

if len(pan) == 10:

    if pan[0:5].isalpha() and pan[5:9].isdigit() and pan[9].isalpha():
        print("Your PAN is Valid")
    else:
        print("Something Went Wrong")
else:
    print("Invalid PAN Length")
