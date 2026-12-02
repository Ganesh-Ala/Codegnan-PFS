print('''6. Share Chocolates (Floor Division)
Distribute chocolates equally among students. Find how many chocolates each student gets.
Test Case 1
Input:
24\n6

Output:
Each student gets = 4
Test Case 2
Input:
100\n8

Output:
Each student gets = 12   ''')
print()

no_of_chocolates = int(input("Enter No.of Chocolates: "))
no_of_students = int(input("Enter No.of Students: "))
gets =  no_of_chocolates // no_of_students
print("Each Student Gets =", gets)