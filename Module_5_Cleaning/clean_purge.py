# --- HANDLING MISSING DATA: STRATEGY 1 (DROP) ---
import pandas as pd

# 1. LOAD THE DATA
df = pd.read_csv("netflix_titles.csv")

print("--- THE PURGE EXPERIMENT ---")

# 2. CHECK INITIAL SIZE
# Let's see how many movies we start with.
print(f"Original Row Count: {df.shape[0]}")

# 3. THE NUCLEAR OPTION (Simple Drop)
# This removes ANY row that has even ONE missing value.
# If a movie has a Title, Year, and Rating, but misses the Director... IT IS DELETED.
df_nuclear = df.dropna()

print(f"Row Count after Nuclear Purge: {df_nuclear.shape[0]}")

# Calculate the loss
lost_rows = df.shape[0] - df_nuclear.shape[0]
print(f"DATA LOST: {lost_rows} rows were deleted.")

# 4. THE SURGICAL OPTION (Subset Drop)
# Instead of checking every column, let's only delete rows if 
# SPECIFIC important columns are missing (e.g., Date Added).
# We keep the row even if 'Director' is missing.
df_surgical = df.dropna(subset=['date_added', 'rating'])

print("\n--- THE SURGICAL DROP ---")
print(f"Row Count after Surgical Drop: {df_surgical.shape[0]}")
print("(Notice we saved thousands of movies by being specific!)")
