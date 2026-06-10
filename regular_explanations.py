# Using Regular Expressions in Python, re module
import re

# Example of using re to find all occurrences of a pattern in a string
text = "The rain in Spain stays mainly in the plain."

# Find all words that start with 'S' or 's'
pattern = r'\b[Ss]\w*'
matches = re.findall(pattern, text)
print("Words starting with 'S' or 's':", matches)

# Example of using re to replace a pattern in a string
# Replace all occurrences of 'ain' with 'XXX'
pattern = r'ain'
replaced_text = re.sub(pattern, 'XXX', text)
print("Text after replacement:", replaced_text)

# Example of using re to split a string based on a pattern
# Split the text into words using space as a delimiter
pattern = r'\s+'
words = re.split(pattern, text)
print("Words in the text:", words)

# Example of using re to search for a pattern in a string
# Search for the first occurrence of 'Spain' in the text
pattern = r'Spain'
match = re.search(pattern, text)
if match:
    print("Found 'Spain' at position:", match.start())
else:
    print("Pattern not found.")

# Example of using re to match a pattern at the beginning of a string
# Check if the text starts with 'The'
pattern = r'^The'
if re.match(pattern, text):
    print("The text starts with 'The'.")
else:
    print("The text does not start with 'The'.")

# Example of using re to match a pattern at the end of a string
# Check if the text ends with 'plain.'
pattern = r'plain\.$'
if re.search(pattern, text):
    print("The text ends with 'plain.'.")
else:
    print("The text does not end with 'plain.'.")

