print('''11. Cab or Bus
If a person's travel budget is ₹150 or more, suggest a cab; otherwise, suggest a bus.
Test Case 1
Input: Budget: 250
Output: Travel by cab
Test Case 2
Input: Budget: 60
Output: Travel by bus ''')
print()

budget = int(input("Enter Your Budget: "))
if budget >= 150:
    print("Travel by cab")
else:
    print("Travel by bus")