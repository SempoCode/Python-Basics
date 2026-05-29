pi = 3.14159
radius = 5

# Arithemetic operators (+, -, *, /, //, %, **)
area = pi * radius ** 2
print("Area of the circle: ", area)
print("\n")

volume = (4 / 3) * pi * radius ** 3
print("Volume of the sphere: ", volume)
print("\n")

length = 11
width = 5
perimeter = 2 * (length + width)
print("The perimeter of a rectangle: ", perimeter)
print("\n")

#Subtraction
difference = length - width
print("Difference between length and width: ", difference)
print("\n")

# Modulo operator
remainder = length % width
print("Remainder when length is divided by width: ", remainder)
print("\n")

# Floor division
floor_division = length // width
print("Floor division of length by width: ", floor_division)
print("\n")

# Comparison operators (==, !=, >, <, >=, <=)
print("Is length equal to width? ", length == width)
print("Is length not equal to width? ", length != width)
print("Is length greater than width? ", length > width)
print("Is length less than width? ", length < width)
print("Is length greater or equal to width? ", length >= width)
print("Is length less or equal to width? ", length <= width)
print("\n")

# Logical operators (and, or, not)
is_valid = True
is_active = False

print("Is the object valid and active? ", is_valid and is_active)
print("Is the object valid or active? ", is_valid or is_active)
print("Is the object not valid? ", not is_valid)
print("\n")

# Assignment operators (=, +=, -=, *=, /=, //=, %=, **=)
counter = 0
counter += 1 # Incrementing the counter by 1
print("Counter after incrementing: ", counter)
counter *= 2 # Doubling the counter
print("Counter after doubling: ", counter)
counter -= 3 # Decrementing the counter by 3
print("Counter after decrementing: ", counter)
counter /= 2 # Dividing the counter by 2
print("Counter after dividing: ", counter)
counter **= 2 # Squaring the counter
print("Counter after squaring: ", counter)
counter //= 3 # Floor dividing the counter by 3
print("Counter after floor dividing: ", counter)
counter %= 4 # Modulo operation on the counter by 4
print("Counter after modulo operation: ", counter)
print("\n")

# Bitwise operators (&, |, ^, ~, <<, >>)
a = 5  # In binary: 0101
b = 3  # In binary: 0011
print("Bitwise AND (a & b): ", a & b)  # Output: 1 (0001)
print("Bitwise OR (a | b): ", a | b)   # Output: 7 (0111)
print("Bitwise XOR (a ^ b): ", a ^ b)  # Output: 6 (0110)
print("Bitwise NOT (~a): ", ~a)         # Output: -6 (1010 in two's complement)
print("Left shift (a << 1): ", a << 1)  # Output: 10 (1010)
print("Right shift (a >> 1): ", a >> 1) # Output: 2 (0010)  
print("\n")

# Identity operators (is, is not)
x = [1, 2, 3]
y = x
z = [1, 2, 3]
print("Is x the same object as y? ", x is y)  # True
print("Is x the same object as z? ", x is z)  # False
print("Is x not the same object as z? ", x is not z)  # True
print("\n")

# Membership operators (in, not in)
my_string = "Hello, World!"
print("Is 'Hello' in my_string? ", "Hello" in my_string)  # True
print("Is 'Python' in my_string? ", "Python" in my_string)  # False
print("Is 'Python' not in my_string? ", "Python" not in my_string)  # True
print("\n")

# Operator precedence
result = 3 + 4 * 2 / (1 - 5) ** 2
print("Result of the expression: ", result)  # Output: 3.5
print("\n")

# Using parentheses to change precedence
result_with_parentheses = (3 + 4) * 2 / (1 - 5) ** 2
print("Result of the expression with parentheses: ", result_with_parentheses)  # Output: 7.0 
print("\n")

