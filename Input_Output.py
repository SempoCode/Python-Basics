# Getting user input and displaying output
# Get user input
name = input("What is your name? ")
age = input("How old are you? ")

# Display output
print(f"Hello, {name}! You are {age} years old.")

# Converting the input to other data types
weight = float(input("What is your height in kg? "))
height = float(input("What is your weight in m? "))

# Using the input in calculations
BMI = weight / (height ** 2)
print(f"Hello, {name}! Your BMI is: {BMI:.2f}")

age_next_year = int(age) + 1
print(f"Next year, you will be {age_next_year} years old.")

# Using the split method to get multiple inputs
first_name, last_name = input("Enter your first and last name separated by a space: ").split()
print(f"Your first name is {first_name} and your last name is {last_name}.")

array_input = input("Enter a list of numbers separated by commas: ")
numbers = [float(num) for num in array_input.split(",")]
print(f"You entered the numbers: {numbers}")