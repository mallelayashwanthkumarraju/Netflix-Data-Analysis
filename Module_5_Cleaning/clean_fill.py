# --- HANDLING MISSING DATA: STRATEGY 2 (FILL) ---
import pandas as pd

# 1. LOAD THE DATA
df = pd.read_csv("netflix_titles.csv")

print("--- BEFORE CLEANING ---")
# Check how many missing directors we have.
missing_directors = df['director'].isnull().sum()
print(f"Missing Directors: {missing_directors}")

# 2. THE FILL OPERATION (Imputation)
# We select the column: df['director']
# We call .fillna() and pass the value we want to plug into the holes.
# IMPORTANT: By default, Pandas returns a copy. We must assign it back to the column.
df['director'] = df['director'].fillna("Unknown Director")

# Let's also fill missing 'country' with "World"
df['country'] = df['country'].fillna("World")

print("\n--- AFTER CLEANING ---")

# 3. VERIFY THE REPAIR
# If successful, the sum of nulls should now be ZERO.
new_missing_count = df['director'].isnull().sum()
print(f"Missing Directors: {new_missing_count}")

# 4. PROOF
# Let's look at a row that used to be empty.
# We search for our new placeholder.
print("\n--- SAMPLE OF REPAIRED DATA ---")
print(df[df['director'] == "Unknown Director"].head(3))
