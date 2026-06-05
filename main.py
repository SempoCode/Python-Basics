# Importing the module frommy_package
from my_package import math_utils as mu

# Example usage of the math_utils module
if __name__ == "__main__":
    a = 10
    b = 5

    print(f"Addition: {a} + {b} = {mu.add(a, b)}")
    print(f"Subtraction: {a} - {b} = {mu.subtract(a, b)}")
    print(f"Multiplication: {a} * {b} = {mu.multiply(a, b)}")
    print(f"Division: {a} / {b} = {mu.divide(a, b)}")
    print(f"Power: {a} ** {b} = {mu.power(a, b)}")
    print(f"Square Root of {a}: {mu.square_root(a)}")
    print(f"Factorial of 5: {mu.factorial(5)}")

    # Testing error handling
    try:        print(mu.divide(a, 0))
    except ValueError as e:        print(e)

    try:        print(mu.factorial(-1))
    except ValueError as e:        print(e)
    try:        print(mu.square_root(-1))
    except ValueError as e:        print(e)
    
print(dir(mu))

print(help(mu.__loader__))
