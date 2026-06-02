# Import the platform library to get system details
import platform
# Import the sys library to get specific python parameters
import sys

# Define a variable for our "Car" model
car_model = "VS Code Data Workbench"

# Get the Python version (The Engine Model)
# We use platform.python_version() to get a clean number string
engine_version = platform.python_version()

# Get the location of the engine (where it is installed on your drive)
engine_location = sys.executable

print("--- DIAGNOSTIC REPORT ---")
print(f"Vehicle: {car_model}")
print(f"Engine Status: ONLINE")
print(f"Engine Version: {engine_version}")
print(f"Engine Location: {engine_location}")

# Perform a simple math calculation to test horsepower
# 2 to the power of 10
power_test = 2 ** 10 
print(f"Power Test (2^10): {power_test}")
print("-------------------------")