# Import the 'os' library (Operating System)
# This library allows Python to talk to your computer's folders and paths.
import os

# Get the current working directory (where this code is running from)
# os.getcwd() stands for "Get Current Working Directory"
current_location = os.getcwd()

# Define a welcome message
# We use a string variable to hold text data
message = "I am ready to analyze Netflix data!"

# PRINT the results
# This will show us exactly where VS Code thinks it is located
print(f"--- INSTALLATION VERIFICATION ---")
print(f"Status: {message}")
print(f"Active Folder: {current_location}")
print(f"---------------------------------")