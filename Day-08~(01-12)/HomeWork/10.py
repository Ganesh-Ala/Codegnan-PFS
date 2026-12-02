print('''10. Salary with Bonus (Addition)
Given monthly salary and bonus, calculate the total salary.
Test Case 1
Input:
25000\n5000

Output:
Total salary = 30000
Test Case 2
Input:
35000\n7500

Output:
Total salary = 42500   ''')
print()

salary = int(input("Enter Your Salary: "))
bonus = int(input("Enter Your Bonus: "))
total_salary = salary + bonus
print("Total salary =", total_salary)