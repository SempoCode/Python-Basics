# Understanding JSON in Python
import json

# Example of converting a Python dictionary to a JSON string
data = {
    "name": "Alice",
    "age": 30,
    #"city": "New York"
    "Address": {
        "street": "123 Main St",
        "city": "New York",
        "zip": "10001"
    }
}
json_string = json.dumps(data)
print("JSON string:", json_string)

# Example of converting a JSON string back to a Python dictionary
json_string = '{"name": "Alice", "age": 30, "city": "New York"}'
data_dict = json.loads(json_string)
print("Python dictionary:", data_dict)

# Example of writing JSON data to a file
with open('generated_files/data.json', 'w') as json_file:
    json.dump(data, json_file, indent=4)

# Example of reading JSON data from a file
with open('generated_files/data.json', 'r') as json_file:
    data_from_file = json.load(json_file)
    print("Data read from file:", data_from_file)

# Example of handling JSON with nested structures
nested_data = {
    "name": "Alice",
    "age": 30,
    "address": {
        "street": "123 Main St",
        "city": "New York",
        "zip": "10001"
    }
}
json_string = json.dumps(nested_data)
print("Nested JSON string:", json_string)

# Example of handling JSON with lists
list_data = {
    "name": "Alice",
    "age": 30,
    "hobbies": ["reading", "swimming", "coding"]
}
json_string = json.dumps(list_data)
print("List JSON string:", json_string)

