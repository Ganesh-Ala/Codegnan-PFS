print('''7. Remaining Chocolates (Modulus)
After distributing chocolates equally, find how many chocolates remain.
Test Case 1
Input:
24\n5

Output:
Remaining chocolates = 4
Test Case 2
Input:
50\n8

Output:
Remaining chocolates = 2  ''')
print()

chocolates = int(input("Enter Total Number of Chocolates: "))
no_of_students = int(input("Enter Number of Students: "))
remain = chocolates % no_of_students
print("Remaining chocolates =", remain)