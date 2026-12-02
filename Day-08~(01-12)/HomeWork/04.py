print('''4. Total Marks (Addition)
Given marks in three subjects, calculate the total marks.
Test Case 1
Input:
80\n75\n90

Output:
Total marks = 245
Test Case 2
Input:
65\n88\n72

Output:
Total marks = 225  ''')
print()

sub1 = int(input("Enter Subject 1 Marks: "))
sub2 = int(input("Enter Subject 2 Marks: "))
sub3 = int(input("Enter Subject 3 Marks: "))
total_marks = sub1 + sub2 + sub3
print("Total marks =", total_marks)