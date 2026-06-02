# --- MODULE 4 FINAL PROJECT: THE DATA LOADER ---
import pandas as pd  # Import the library with the standard alias
import os            # Import OS to check file paths

print("--- NETFLIX DATA PIPELINE INITIATED ---\n")

# 1. SETUP THE FILE PATH
script_dir = os.path.dirname(__file__)
filename = os.path.join(script_dir, "netflix_titles.csv")

# 2. CHECK IF DATA EXISTS (Defensive Programming)
if not os.path.exists(filename):
    print(f"❌ CRITICAL ERROR: File '{filename}' not found.")
    print("   Please drag the CSV file into this folder.")
    exit()  # Stop the script immediately so it doesn't crash later

# 3. LOAD THE DATA
# We read the CSV into a DataFrame called 'df'
df = pd.read_csv(filename)
print(f"✅ SUCCESS: Loaded '{filename}' into memory.\n")

# 4. GENERATE THE HEALTH REPORT
print("--- DATASET VITALS ---")

# Shape: (Rows, Columns)
rows, cols = df.shape
print(f"📊 Volume: {rows} Rows | {cols} Columns")

# Column Names
print(f"📋 Columns: {list(df.columns)}")

# Missing Data Check (Advanced Preview)
# This checks if any column is completely empty
print("\n--- DATA TYPE CHECK ---")
df.info()

# 5. PREVIEW SAMPLE
print("\n--- LATEST 3 ENTRIES (TAIL) ---")
# showing the last 3 items gives us a look at the most recent additions
print(df.tail(3))

print("\n--- PIPELINE COMPLETE ---")
