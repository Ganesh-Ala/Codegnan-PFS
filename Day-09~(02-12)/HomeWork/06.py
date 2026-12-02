print('''6. ATM Withdrawal
If the withdrawal amount is less than or equal to the account balance, display Withdrawal successful; otherwise, display Insufficient balance.
Test Case 1
Input: Balance: 5000, Withdrawal: 2000
Output: Withdrawal successful
Test Case 2
Input: Balance: 1500, Withdrawal: 2000
Output: Insufficient balance  ''')
print()

account_balance = int(input("Enter Your Account Balance: "))
withdrawal_amount = int(input("Enter Your Withdrawl Amount: "))
if withdrawal_amount <= account_balance:
    print("Withdrawal successful")
else:
    print("Insufficient balance")