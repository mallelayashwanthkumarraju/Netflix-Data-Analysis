# --- THE DAMAGE REPORT (Counting Missing Values) ---
import pandas as pd

# 1. LOAD THE DATA
df = pd.read_csv("netflix_titles.csv")

print("--- ANALYZING MISSING DATA ---")

# 2. THE ISNULL() CHECK
# This command looks at every single cell.
# If it's empty (NaN), it returns True. If it has data, it returns False.
# However, printing this directly just shows a giant table of "True/False", which is hard to read.
raw_check = df.isnull()

# 3. THE SUM() TRICK
# In Python, True = 1 and False = 0.
# So if we sum() the columns, we are adding up all the "True" (Empty) values.
missing_counts = df.isnull().sum()

# 4. REPORTING
print("Missing values per column:")
print(missing_counts)

# 5. PERCENTAGE CHECK (Pro Tip)
# Sometimes it's easier to understand percentages than raw numbers.
# We divide missing counts by total rows and multiply by 100.
total_rows = len(df)
missing_percentage = (missing_counts / total_rows) * 100

print("\n--- PERCENTAGE MISSING ---")
print(missing_percentage)
