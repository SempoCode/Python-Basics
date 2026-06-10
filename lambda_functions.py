# Using lambda functions
# A lambda function is a small anonymous function that can take any number of arguments, but can only have one expression. The expression is evaluated and returned when the function is called.
# Example of a lambda function that adds two numbers
add = lambda x, y: x + y
print("Addition using lambda function: ", add(10, 5))

# Example of a lambda function that multiplies two numbers
multiply = lambda x, y: x * y
print("Multiplication using lambda function: ", multiply(10, 5))

# Example of a lambda function that checks if a number is even or odd
is_even = lambda x: "Even" if x % 2 == 0 else "Odd"
print("Check if 10 is even or odd using lambda function: ", is_even(10))
print("Check if 7 is even or odd using lambda function: ", is_even(7))

# Example of a lambda function that sorts a list of tuples based on the second element
data = [(1, 'b'), (2, 'a'), (3, 'c')]
sorted_data = sorted(data, key=lambda x: x[1])
print("Sorted data using lambda function: ", sorted_data)

# Example of a lambda function that filters a list of numbers to get only the even numbers
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers)) 
print("Even numbers using lambda function: ", even_numbers)

# Example of a lambda function that maps a list of numbers to their squares
squared_numbers = list(map(lambda x: x ** 2, numbers))
print("Squared numbers using lambda function: ", squared_numbers)