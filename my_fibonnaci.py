# Fibonacci sequence
fib_list = []
def fib(x):
    for i in range(x):
        if i == 0 or i == 1:
            fib_list.append(i)
        else:
            fib_list.append(fib_list[i-1] + fib_list[i-2])
    return fib_list

n = int(input("Enter the number of Fibonacci numbers to generate: "))
print(f"The first {n} Fibonacci numbers are: {fib(n)}")


# Using the Fibonacci function to calculate the nth Fibonacci number
def fib_n(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib_n(n-1) + fib_n(n-2)

n = int(input("Enter the position of the Fibonacci number to calculate: "))
print(f"The {n}th Fibonacci number is: {fib_n(n)}")

# Using memoization to optimize the Fibonacci function
memo = {}
def fib_memo(n):
    if n in memo:
        return memo[n]
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        memo[n] = fib_memo(n-1) + fib_memo(n-2)
        return memo[n]

n = int(input("Enter the position of the Fibonacci number to calculate with memoization: "))
print(f"The {n}th Fibonacci number is: {fib_memo(n)}")

# Using an iterative approach to calculate the nth Fibonacci number
def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

n = int(input("Enter the position of the Fibonacci number to calculate iteratively: "))
print(f"The {n}th Fibonacci number is: {fib_iter(n)}")

# Using a generator to generate Fibonacci numbers
def fib_generator(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

n = int(input("Enter the number of Fibonacci numbers to generate with the generator: "))
print(f"The first {n} Fibonacci numbers are: {list(fib_generator(n))}")