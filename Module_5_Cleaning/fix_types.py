# --- STANDARDIZING DATA TYPES (CASTING) ---
import pandas as pd

# 1. LOAD THE DATA
df = pd.read_csv("netflix_titles.csv")

print("--- 1. THE SETUP (Simulating Dirty Data) ---")
# Let's pretend the 'release_year' was loaded as Text (String) by mistake.
# We force it to be a string using .astype(str)
df['release_year'] = df['release_year'].astype(str)

# Verify the damage using .info()
# Look for 'release_year' -> it should now say 'object' (which means String)
df.info()

print("\n--- 2. THE PROBLEM ---")
# Let's try to see how old the movies are by subtracting the year.
try:
    # This will FAIL or act weird because you can't subtract Text from Numbers.
    # Logic: 2024 - "2020" = ERROR
    df['age'] = 2024 - df['release_year']
except Exception as e:
    print(f"❌ MATH ERROR: {e}")
    print("   (We cannot do math on Strings!)")

print("\n--- 3. THE FIX (Casting) ---")
# We use .astype(int) to convert the text "2020" back into the number 2020.
df['release_year'] = df['release_year'].astype(int)

# Now we can do the math!
df['age'] = 2024 - df['release_year']

print("✅ Math Successful!")
print(df[['title', 'release_year', 'age']].head(3))

print("\n--- 4. FINAL CHECK ---")
# Verify 'release_year' is back to 'int64'
print(df['release_year'].dtype)
