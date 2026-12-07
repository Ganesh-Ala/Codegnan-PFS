print('''
String Operations
1.String Concatination: Joinos Multiple Strings as Single String Ising '+' Operator.
2.String Repetation: Repeats same string specified times using "*" Operator.
''')

print("String Concatination")
n1 = "ala"
n2 = "ganesh"
fn = n1 + n2
print(n1 + " " + n2)
print()

print("String Repetation")
s = "Python"
print(s * 100)
print("-" * 100)
print("*" * 100)
print(0 * 50)
print("0 " * 30)
print()

print("Check wether the String Contains Vowles or Not")
name = (input())
if "a" or "e" or "i" or "o" or "u" in name:
    print("Yes, Vowles are present")
else:
    print("Not Present")