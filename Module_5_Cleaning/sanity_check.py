# --- THE SANITY CHECK (.describe) ---
import pandas as pd

# 1. LOAD THE DATA
df = pd.read_csv("netflix_titles.csv")

print("--- STATISTICAL SUMMARY ---")

# 2. RUN DESCRIBE
# .describe() ignores text columns and only looks at Numbers (Int/Float).
# It calculates: Count, Mean (Average), Min, Max, and Percentiles.
stats = df.describe()

print(stats)

print("\n--- ANALYSIS ---")
# Let's interpret the 'release_year' column specifically.
max_year = df['release_year'].max()
min_year = df['release_year'].min()

print(f"Oldest Movie: {min_year}")
print(f"Newest Movie: {max_year}")

# 3. LOGIC CHECK
# We write code to alert us if things look crazy.
if min_year < 1900:
    print("⚠️ WARNING: We have suspicious ancient movies!")
else:
    print("✅ Logic Check: No ancient movies found.")

if max_year > 2025:
    print(f"⚠️ WARNING: We have movies from the future! ({max_year})")
else:
    print("✅ Logic Check: No future movies found.")
