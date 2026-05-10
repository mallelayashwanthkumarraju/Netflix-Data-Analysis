# Import the sys library to check which version of Python is running
import sys 

# Variable to store the course name (String data type)
course_name = "The Netflix Data Analyst"

# Variable to store the current status (String data type)
status = "Environment Setup Complete"

# PRINT command: This displays text in your terminal
# We are using an f-string (f"...") to insert our variables into the sentence
print(f"--- System Check ---")
print(f"Course: {course_name}")
print(f"Status: {status}")
print(f"Python Version: {sys.version}")
print(f"--- Ready for Analysis ---")