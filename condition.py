name = "Paul"
age = 30
weight = 75.5

# Using if-elif-else statements
if age < 18:
    print("You are a minor")
elif age < 65:
    print ("You are an adult")
else:
    print("You are a senior citizen")

print("\n")
# Using nested if statements
if weight < 50:
    print("You are underweight")
elif weight < 80:
    print("You have a normal weight")
else:    print("You are overweight")

print("\n")
# Using logical operators to combine conditions
if age < 18 and weight < 50:
    print("You are a minor and underweight")
elif age < 18 and weight >= 50:
    print("You are a minor and have a normal weight or are overweight")
elif age >= 18 and age < 65 and weight < 50:
    print("You are an adult and underweight")
elif age >= 18 and age < 65 and weight >= 50:
    print("You are an adult and have a normal weight or are overweight")
elif age >= 65 and weight < 50:
    print("You are a senior citizen and underweight")
elif age >= 65 and weight >= 50:
    print("You are a senior citizen and have a normal weight or are overweight")
else:    print("Invalid input")

print("\n")
# Using the ternary operator for a simple condition
status = "minor" if age < 18 else "adult or senior citizen"
print("You are a ", status)

print("\n")
# Using the match-case statement (available in Python 3.10 and later)
match age:
    case _ if age < 18:
        print("You are a minor")
    case _ if age < 65:
        print("You are an adult")
    case _:
        print("You are a senior citizen")

print("\n")
# Using the match-case statement with multiple conditions
match (age, weight):
    case (a, w) if a < 18 and w < 50:
        print("You are a minor and underweight")
    case (a, w) if a < 18 and w >= 50:
        print("You are a minor and have a normal weight or are overweight")
    case (a, w) if a >= 18 and a < 65 and w < 50:
        print("You are an adult and underweight")
    case (a, w) if a >= 18 and a < 65 and w >= 50:
        print("You are an adult and have a normal weight or are overweight")
    case (a, w) if a >= 65 and w < 50:
        print("You are a senior citizen and underweight")
    case (a, w) if a >= 65 and w >= 50:
        print("You are a senior citizen and have a normal weight or are overweight")
    case _:
        print("Invalid input")

