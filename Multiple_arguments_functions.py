# Multiple Function Arguments in Python
def calculate_area(length, width):
    return length * width

length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

area = calculate_area(length, width)
print(f"The area of the rectangle is: {area}")

def calculate_volume(length, width, height):
    return length * width * height
length = float(input("Enter the length of the rectangular prism: "))
width = float(input("Enter the width of the rectangular prism: "))  
height = float(input("Enter the height of the rectangular prism: "))
volume = calculate_volume(length, width, height)
print(f"The volume of the rectangular prism is: {volume}")

# Allowing as many arguments as needed using *args
def calculate_sum(*args):
    return sum(args)
numbers = input("Enter numbers to sum, separated by spaces: ")
numbers_list = [float(num) for num in numbers.split()]
total_sum = calculate_sum(*numbers_list)
print(f"The sum of the numbers is: {total_sum}")

# Allowing keyword arguments using **kwargs
def display_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

name = input("Enter your name: ")
age = input("Enter your age: ")
display_info(name=name, age=age)