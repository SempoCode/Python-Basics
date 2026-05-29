# for loop
prime = [2, 3, 5, 7]
for num in prime:
    print(num)

print("\n")

# while loop
count = 0
while count < 5:
    print(count)
    count += 1

print("\n")

# Nested loops
for i in range(1, 8):
    for j in range(1,8):
        print(f"{i} x {j} = {i * j}")

print("\n")
# Loop with else clause
for num in range(2, 10):
    for divisor in range(2, 10):
        if num % divisor == 0 and num != divisor:
            print(f"{num} is divisible by {divisor}")
    else:
        print(f"{num} is a prime number")

print("\n")
# Loop control statements
for num in range(1, 10):
    if num % 2 == 0:
        continue # Skip even numbers
    if num == 7:
        break # Exit the loop when num is 7
    print(num)

print("\n")

# Using the enumerate() function to get index and value
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"Index: {index}, Fruit: {fruit}")

print("\n")
# Using the zip() function to iterate over multiple sequences
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"Name: {name}, Age: {age}")

print("\n")
# Using the range() function to generate a sequence of numbers
for num in range(1, 11):
    print(num)

print("\n")

# Using the reversed() function to iterate over a sequence in reverse order
numbers = [1, 2, 3, 4, 5]
for num in reversed(numbers):
    print(num)

print("\n")
# Using the sorted() function to iterate over a sequence in sorted order
unsorted_numbers = [5, 2, 9, 1, 5]
for num in sorted(unsorted_numbers):
    print(num)
