# --- SYSTEM CHECK: IS THE APP STORE (PIP) OPEN? ---

import sys        # Imports tools to talk to the Python System
import subprocess # Imports tools to run terminal commands from inside the script

print("--- PIP DIAGNOSTIC REPORT ---")

# 1. IDENTIFY THE PYTHON INTERPRETER
# This tells us exactly which 'phone' (Python version) we are using.
print(f"Python Location: {sys.executable}")

print("\n--- CHECKING PIP VERSION ---")

# 2. RUN THE PIP CHECK
# We are asking Python to run its module (-m) named 'pip' and check the version.
try:
    # This simulates typing 'python -m pip --version' in the terminal
    subprocess.check_call([sys.executable, '-m', 'pip', '--version'])
    print("\n✅ SUCCESS: PIP is installed and active.")
    print("   (You are ready to install Pandas in the next lesson!)")
    
except subprocess.CalledProcessError:
    print("\n❌ ERROR: PIP was found but returned an error.")
except FileNotFoundError:
    print("\n❌ CRITICAL: PIP is not installed on this system.")
