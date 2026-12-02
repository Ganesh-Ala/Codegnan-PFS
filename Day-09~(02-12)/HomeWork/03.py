print('''3. Voting Eligibility
If a person's age is 18 or above, display Eligible to vote; otherwise, display Not eligible to vote.
Test Case 1
Input: Age: 22
Output: Eligible to vote
Test Case 2
Input: Age: 16
Output: Not eligible to vote  ''')
print()

age = int(input("Enter Your Age: "))
if age >= 18:
    print("eligible to vote")
else: 
    print("Not eligible to vote")