# Initializing list
my_list = []

# Adding elements to the list
my_list.append(12)
my_list.append(3.14)
my_list.append("Hello, Python!")

print("My list:", my_list)

#Accessing list elements
my_list1 = [1, 2, 3, 4, 5]
print("First element: ", my_list1[0]) # Accessing the first element
print("Last element:", my_list1[-1]) # Accessing the last element

#Modifying the list
my_list1[2] = 10 # Changing the value at index 2

# Iterating through the list
for x in my_list1:
    print(x)

# List slicing
print("Sliced list (first 3 elements) :", my_list1[:3])
print("Sliced list (last 2 elements): ", my_list1[:-2])

# List length
print("Length of the list: ", len(my_list1))

# List concatenation
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined_list = list1 + list2
print("Combined list: ", combined_list)

# List repetiotion
repeated_list = list1 * 3
print("Repeated list: ", repeated_list)

#List methods
my_list1.append(17) # Adding an element to the end of the list
print("List after appending 17: ", my_list1)
my_list1.insert(2, 8)  # Inserting 8 at the index 2
print("List after inserting 8 at index 2: ", my_list1)
my_list1.remove(10) # Removing the first occurence of 10
print("List after removing 10: ", my_list1)
my_list1.pop() # Removing the last element
print("List after popping the last element:", my_list1)
my_list1.clear() # Removing all elements from the list
print("List after clearing: ", my_list1)

# List comprehension
squared_list = [x**2 for x in range(1, 6)]
print("Squared list:", squared_list)

# Nested lists
nested_list = [[1, 2], [3, 4], [5, 6]]
print("Nested list: ", nested_list)
print("First sublist: ", nested_list[0]) # Accessing the first sublist
print("First element of the first sublist:", nested_list[0][0]) # Accessing the first element of the first sublist

# List membership
print("Is 3 in my_list1? ", 3 in my_list1)
print("Is 10 in my_list1? ", 10 in my_list1)

# List Sorting
my_list2 = [5, 2, 9, 1, 5, 6]
my_list2.sort() # Sorting the list in place
print("Sorted list: ", my_list2)
my_list2.sort(reverse=True) # Sorting the list in reverse order
print("Reverse sorted list: ", my_list2)
my_list3 = sorted(my_list2) # Creating a new sorted list
print("New sorted list: ", my_list3)

