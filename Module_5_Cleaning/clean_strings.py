# --- CLEANING TEXT STRINGS (.str accessor) ---
import pandas as pd

# 1. LOAD THE DATA
df = pd.read_csv("netflix_titles.csv")

print("--- 1. THE SETUP (Simulating Dirty Data) ---")
# Let's purposefully mess up the 'country' column to learn how to fix it.
# We will make some uppercase, some lowercase, and add spaces to 'United States'.
# Don't worry about the complex syntax here; just know we are making it messy!
df.loc[0:10, 'country'] = "United States "  # Extra space at end
df.loc[11:20, 'country'] = "united states"  # All lowercase

# 2. THE PROBLEM
# Let's count how many movies are from the US.
# It SHOULD be grouped together, but look what happens:
print("\n--- RAW COUNTS (Messy) ---")
print(df['country'].value_counts().head(5))
# You will likely see "United States", "United States ", and "united states" as separate entries.

print("\n--- 3. THE FIX (String Cleaning) ---")

# STEP A: Remove Whitespace (.str.strip())
# This deletes invisible spaces from the start and end of the text.
df['country'] = df['country'].str.strip()

# STEP B: Standardize Case (.str.title())
# This makes it "Title Case" (First letter Capital, rest lowercase).
# You could also use .lower() or .upper().
df['country'] = df['country'].str.title()

print("✅ Cleaning Complete.")

print("\n--- 4. VERIFY ---")
# Now run the count again. All variations should be merged into one.
print(df['country'].value_counts().head(5))
