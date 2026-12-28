# In Python, We don't have seperate concepts like passby value and pass by reference. 
# but In Python, Always arguments references shares with Parameters.
# Based on the Arguments Mutability wise, It behaves like either pass by value or pass by reference
# Immutable Parameter datatypes(i.e, int, float, string, tuple) are behave like pass by value
# Mutable Parameter datatypes(i.e, list, set, dict) are behave like pass by refernce

print('Pass by Value')

def counter(a):
    print('Before Operation:', id(a))
    a = a + 1
    print('After Operation:', id(a))
    return a

x = 10
print('outside the function:', id(x))
res = counter(x)
print('outside after Function Execution:', id(x))
print(x)
print(res)

print()