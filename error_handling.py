# How to handle errors in Python
# Example of handling exceptions using try-except

try:
    # Code that may raise an exception
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 / num2
    print(f"The result of {num1} divided by {num2} is: {result}")
except ValueError:
    print("Please enter valid integers.")
except ZeroDivisionError:
    print("The second number cannot be zero.")

# Example of handling multiple exceptions
try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 / num2
    print(f"The result of {num1} divided by {num2} is: {result}")
except (ValueError, ZeroDivisionError) as e:
    print(f"An error occurred: {e}")
