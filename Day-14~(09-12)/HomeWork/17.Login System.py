print('''
17. Username and Password Login System
Accept username and password. 
Valid username is admin and password is Python@123. 
Username comparison must be case-insensitive; 
password comparison must be case-sensitive.
''')
print()

username = input("Enter User Name: ").lower().strip()
password = input("Enter Your PassWord: ")

if username == "admin" and password == "Python@123":
    print("Login Successful")
else:
    print("Login Failed")