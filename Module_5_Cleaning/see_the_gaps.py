# --- VISUALIZING THE GAPS (BOOLEAN MASKING) ---
import pandas as pd

# 1. LOAD THE DATA
df = pd.read_csv("netflix_titles.csv")

print("--- INSPECTING MISSING DIRECTORS ---")

# 2. CREATE THE MASK (The Condition)
# This creates a long list of True/False values.
# True = The cast is missing. False = The cast is there.
is_missing_cast = df['cast'].isnull()

# 3. APPLY THE MASK
# We put the True/False list inside the DataFrame brackets df[ ... ]
# Python will only return the rows where the value is True.
broken_rows = df[is_missing_cast]

# 4. VIEW THE EVIDENCE
# Let's see the first 5 rows that have no director.
print("Here are 5 movies with NO director:")
print(broken_rows.head())

print("\n") # Spacing

# 5. CHECKING SPECIFIC EXAMPLES
# Let's look at the 'title' and 'director' columns only, to prove it worked.
# We expect the director column to say 'NaN'.
print(broken_rows[['title', 'cast', 'type']].head(5))

