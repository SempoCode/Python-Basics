# functions
def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    if x != 0 and y != 0:
        return x / y
    else:
        return "Cannot divide by zero"

# Using the functions
num1 = 10
num2 = 5
print("Addition: ", add(num1, num2))
print("Subtraction: ", subtract(num1, num2))
print("Multiplication: ", multiply(num1, num2))
print("Division: ", divide(num1, num2))


def greet(name, greeting):
    print(f"Hello {name}, {greeting}")
    return 0

greet("Paul", "welcome to the world of Python programming!")
