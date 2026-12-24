print("Variable Length Positional Argument")

def addition(*args):
    print(type(args))
    print(args)

    total = sum(args)
    return total

result = addition(10, 20, 30, 40, 50)

print("Sum =", result)