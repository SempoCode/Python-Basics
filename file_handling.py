import csv
#Undersanding file handling in Python is crucial for working with data, configurations, and various types of files. Here’s a comprehensive guide to file handling in Python, covering the basics of opening, reading, writing, and closing files.
# Opening a file
# The open() function is used to open a file. It takes two arguments: the file name and the mode (optional). 
# The mode can be 'r' for reading, 'w' for writing, 'a' for appending, and 'b' for binary mode.
# Example of opening a file for reading
# file = open('example.txt', 'r')
# Example of opening a file for writing
# file = open('example.txt', 'w')

# demonstrating opening file for reading
with open('generated_files/data_dict.csv', 'r') as file:
    read = csv.reader(file)
    for row in read:
        print(row)

with open('generated_files/data_dict.csv', 'a') as file:
    file.write("\nJane,20,California")#Writing a single line


with open('generated_files/data_dict.csv', 'r') as file:
    read = csv.reader(file)
    for row in read:
        print(row)

list_str = ["This is the first line", "\nThis is the second line", "\nThis is the third line"]
with open('generated_files/file.txt', 'w') as file:
    file.writelines(list_str) # writing more lines
    
with open('generated_files/file.txt', 'r') as file:
    content = file.read()
    print(content)

with open('generated_files/file.txt', 'a+') as file:
    file.write("\nThis is just appended")
    file.seek(0)
    content = file.read()
    print(content)
