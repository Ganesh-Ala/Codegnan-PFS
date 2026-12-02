print('''13. Weather Condition
If the temperature is 35°C or above, display Hot weather; otherwise, display Normal weather.
Test Case 1
Input: Temperature: 39
Output: Hot weather
Test Case 2
Input: Temperature: 28
Output: Normal weather ''')
print()

temperature = int(input("Enter Current Temperature: "))
if temperature >= 35:
    print("Hot weather")
else:
    print("Normal weather")