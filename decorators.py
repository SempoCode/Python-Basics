# Understanding Decorators in Python
# A simple decorator that prints a message before and after the execution of a function
def my_decorator(func):
    def wrapper():
        print("Before the function is called.")
        func()
        print("After the function is called.")
    return wrapper

# Example of using the decorator
@my_decorator
def say_hello():
    print("Hello, World!") 

# Calling the decorated function
say_hello()

# A more complex decorator that takes arguments
def repeat(num_times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(num_times):
                func(*args, **kwargs)
        return wrapper
    return decorator

# Example of using the decorator with arguments
@repeat(num_times=3)
def greet(name):
    print(f"Hello, {name}!")

# Calling the decorated function with arguments
greet("Alice")