print('''12. Login Password
The correct password is python123. Display Login successful if the entered password matches; otherwise, display Incorrect password.
Test Case 1
Input: Password: python123
Output: Login successful
Test Case 2
Input: Password: hello123
Output: Incorrect password  ''')
print()

og_password = "python123"
password = input("Enter the Password: ")
if password == og_password:
    print("Login successful")
else:
    print("Incorrect password")