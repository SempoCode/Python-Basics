# usinggenerators

def generator():
    
    for i in range(10):
        yield i
        i = i ** 2

for num in generator():
    print(f"Square Numbers using generator: {num}")

# Using a generator with fibonacci numbers
def fib_generator(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Example usage
for num in fib_generator(10):
    print(f"Fibonacci Numbers using generator: {num}")
