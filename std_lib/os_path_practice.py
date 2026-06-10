import os

# Read an environment variable
print("Current Path:", os.environ.get("PATH"))

# Modify/Set an environment variable for subsequent tasks
os.environ["MY_CUSTOM_VAR"] = "SecretValue"
