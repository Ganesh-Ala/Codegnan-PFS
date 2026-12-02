print('''5. Average Marks (Division)
Given marks in three subjects, calculate the average.
Test Case 1
Input:
80\n70\n90

Output:
Average = 80.0
Test Case 2
Input:
65\n85\n75

Output:
Average = 75.0  ''')
print()

sub1 = int(input("Enter Subject 1 Marks: "))
sub2 = int(input("Enter Subject 2 Marks: "))
sub3 = int(input("Enter Subject 3 Marks: "))
average = (sub1 + sub2 + sub3) / 3
print("Average =", average)