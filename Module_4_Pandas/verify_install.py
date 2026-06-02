# --- VERIFY PANDAS INSTALLATION ---

# 1. IMPORT
# We try to bring the library into our script.
# If this line fails, the installation failed.
import pandas as pd 

# Note: We use "as pd" to give it a nickname. 
# Instead of typing "pandas.read_csv", we can type "pd.read_csv". 
# This is the global standard.

# 2. CHECK VERSION
# Let's print the version number to prove it's really there.
print("--- SUCCESS REPORT ---")
print(f"Pandas Version: {pd.__version__}")
print("The 'Excavator' is ready to dig.")
