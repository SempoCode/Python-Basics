# Defing a dictionary
my_dict = {}

# Adding key-value pairs to the dictionary
my_dict['name'] = 'Alice'
my_dict['age'] = 30
my_dict['city'] = 'New York'
my_dict['hobbies'] = ['reading', 'traveling', 'cooking']


# Printing the dictionary
print(f"This is the dictionary: {my_dict}")

# Accessing values using keys
print(f"Name: {my_dict['name']}")  # This will print 'Alice'
print(f"Age: {my_dict['age']}")   # This will print 30
print(f"City: {my_dict['city']}")  # This will print 'New York'
print(f"Hobbies: {my_dict['hobbies']}")  # This will print the list of hobbies
# Modifying values in the dictionary
my_dict['age'] = 31
print(f"Updated age: {my_dict['age']}")  # This will print 31

# Removing a key-value pair from the dictionary
del my_dict['city']
print(f"Dictionary after removing 'city': {my_dict}")

# Checking if a key exists in the dictionary
if 'name' in my_dict:
    print("The key 'name' exists in the dictionary")
else:
    print("The key 'name' does not exist in the dictionary")

# Iterating over the dictionary
for key, value in my_dict.items():
    print(f"{key}: {value}")

# Using the get() method to access values
print(f"Name using get(): {my_dict.get('name')}")  # This will print 'Alice'
print(f"City using get(): {my_dict.get('city', 'Not found')}")  # This will print 'Not found' since 'city' was removed
print(f"Hobbies using get(): {my_dict.get('hobbies', 'Not found')}")  # This will print the list of hobbies

# Using the keys() and values() methods
print(f"Keys: {my_dict.keys()}")  # This will print the keys of the dictionary
print(f"Values: {my_dict.values()}")  # This will print the values of the dictionary

# Using the items() method to get key-value pairs
print(f"Items: {my_dict.items()}")  # This will print the key-value pairs of the dictionary

# Creating a copy of the dictionary
dict_copy = my_dict.copy()
print(f"Copy of the dictionary: {dict_copy}")

# Using the clear() method to remove all items from the dictionary
my_dict.clear()
print(f"Dictionary after clearing: {my_dict}")  # This will print an empty dictionary
print(f"Copy of the dictionary: {dict_copy}")


# Using the fromkeys() method to create a new dictionary with specified keys and a default value
keys = ['name', 'age', 'city']
default_value = 'Unknown'
new_dict = dict.fromkeys(keys, default_value)
print(f"New dictionary: {new_dict}")  # This will print a dictionary with the specified keys and default value

# Using the update() method to add key-value pairs from another dictionary
additional_info = {'name': 'Bob', 'age': 25, 'country': 'USA'}
new_dict.update(additional_info)
print(f"Updated dictionary: {new_dict}")  # This will print the updated dictionary with new key-value pairs
# Using the pop() method to remove a key-value pair and return the value
removed_value = new_dict.pop('city', 'Not found')
print(f"Removed value: {removed_value}")  # This will print 'Unknown' since 'city' was not updated
print(f"Dictionary after popping 'city': {new_dict}")  # This will print the dictionary without the 'city' key

# Using the popitem() method to remove and return an arbitrary key-value pair
removed_item = new_dict.popitem()
print(f"Removed item: {removed_item}")  # This will print an arbitrary key-value pair from the dictionary
print(f"Dictionary after popping an item: {new_dict}")  # This will print the dictionary without the removed key-value pair

# Using the setdefault() method to get the value of a key or set it to a default value if the key does not exist
default_name = new_dict.setdefault('name', 'Default Name')
print(f"Name using setdefault(): {default_name}")  # This will print 'Bob' since 'name' already exists
default_city = new_dict.setdefault('city', 'Default City')
print(f"City using setdefault(): {default_city}")  # This will print 'Default City' since 'city' does not exist