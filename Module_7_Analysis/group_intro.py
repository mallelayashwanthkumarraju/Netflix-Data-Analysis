# --- GROUPING DATA (GROUPBY INTRO) ---
import pandas as pd

# 1. LOAD DATA
df = pd.read_csv("netflix_cleaned.csv")

print("--- 1. CREATING THE GROUPS ---")
# We want to separate the rows based on the 'release_year' column.
# Think of this as creating a "Pile" for every unique year.
by_year = df.groupby('release_year')

# WARNING: If you try to print the group object directly, it looks weird.
print("The Group Object looks like this:")
print(by_year)
# Output: <pandas.core.groupby...DataFrameGroupBy object...>
# This is normal! It's a "Waiting Object." It's waiting for you to tell it WHAT to calculate (Count? Mean? Sum?).

print("\n--- 2. INSPECTING THE GROUPS ---")
# How many groups (years) did we find?
print(f"Number of unique years found: {by_year.ngroups}")

# Let's peek at one specific group (e.g., 2020) just to prove it worked.
# get_group() lets us pull one "Tube" out of the coin sorter.
group_2020 = by_year.get_group(2020)

print(f"Rows in the 2020 Group: {group_2020.shape[0]}")
print(group_2020[['title', 'release_year']].head(3))

print("\n--- 3. THE SNEAK PEEK (SIZE) ---")
# The simplest math we can do is just count the size of each pile.
# This prints the count for EVERY year automatically.
print(by_year.size().tail(5)) # Show the last 5 years
