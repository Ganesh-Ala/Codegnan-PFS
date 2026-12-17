print("Count Total Digits in a Number.")
print()

n = int(input("Enter a Number: "))
count = 0

while n != 0:
    n = n // 10
    count += 1

print("Total Digits:", count)

print("	Negative inputs can cause an infinite loop.")
n = int(input("Enter a Number: "))                 # Get a number from the user
count = 0                                            # Start the digit count at zero

if n < 0:                                            # Check whether the number is negative
    n = -n                                           # Convert it to a positive number

if n == 0:                                           # Check whether the number is zero
    count = 1                                        # Zero has one digit
else:                                                # Count the digits in other numbers
    while n > 0:                                     # Continue while digits remain
        n = n // 10                                  # Remove the last digit
        count += 1                                   # Count the removed digit

print("Total Digits:", count)  