# --- DETECTING DIRTY DATA (MISSING VALUES) ---
import pandas as pd

print("--- DATA HEALTH CHECK ---")

# 1. LOAD THE DATA
# We read the copied CSV file.
df = pd.read_csv("netflix_titles.csv")

# 2. CHECK THE TOTAL VOLUME
# Let's see how many rows we SHOULD have.
# shape returns (rows, columns)
total_rows = df.shape[0] 
print(f"Total Rows in Dataset: {total_rows}")
print("-" * 30)

# 3. RUN THE DIAGNOSTIC (.info)
# Look closely at the "Non-Null Count" column in the output.
# If a column has fewer non-nulls than 'total_rows', it has holes!
df.info()

print("-" * 30)
print("ANALYSIS TASK:")
print("Compare 'Total Rows' vs 'Non-Null Count'.")
print("If they match, the column is clean.")
print("If Non-Null is lower, the column is DIRTY (Missing Data).")
