# --- CHECKING DATA SHAPE & TYPES ---
import pandas as pd
import os
script_dir = os.path.dirname(__file__)
csv_path = os.path.join(script_dir, "netflix_titles.csv")
df = pd.read_csv(csv_path)

print("--- 1. THE DIMENSIONS (.shape) ---")
# .shape is an Attribute (Fact), not a Method (Action).
# It does NOT use parentheses ().
# It returns a Tuple: (Number of Rows, Number of Columns)
dimensions = df.shape
print(f"Data contains {dimensions[0]} rows and {dimensions[1]} columns.")
print(f"Raw Shape: {dimensions}")

print("\n--- 2. THE BLUEPRINT (.info) ---")
# .info() is a Method (Action). It scans the columns and reports their data types.
# It tells us if columns are empty (Null) and what 'type' of data they hold.
df.info()

# HOW TO READ THE OUTPUT:
# 'int64'  = Whole Numbers (e.g., Year 2020)
# 'object' = Text/Strings (e.g., "Star Wars")
# 'float64'= Decimals (e.g., Rating 8.5)
