# C-Style string formatting
name = "Paul"
age = 30
weight = 75.5
print("My name is %s, I am %d years old and I weigh %.1fkg" % (name, age, weight))

# str.format() method
print("My name is {} and I am {} years old and I weigh {}kg".format(name, age, weight))

# Using f-strings (available in python 3.6 and later)
print(f"My name is {name}, I am {age} years old and I weigh {weight}kg")

# Formatting numbers
pi = 3.14159
print("Pi rounded to 2 decimal places: {:.2f}".format(pi))
print(f"Pi rounded to 2 decimal places: {pi:.2f}")
