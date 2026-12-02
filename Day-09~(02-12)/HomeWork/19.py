print('''19. Phone Battery
If battery percentage is 20 or below, display Charge your phone; otherwise, display Battery is sufficient.
Test Case 1
Input: Battery: 15
Output: Charge your phone
Test Case 2
Input: Battery: 65
Output: Battery is sufficient  ''')
print()

power = int(input("Enter Your Battery Percentage: "))
if power <= 20:
    print("Charge your phone")
else:
    print("Battery is sufficient")