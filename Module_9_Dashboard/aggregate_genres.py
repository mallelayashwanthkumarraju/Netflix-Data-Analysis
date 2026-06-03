# --- AGGREGATING CATEGORIES (THE MATH) ---
import pandas as pd

# 1. LOAD DATA
filename = "netflix_cleaned.csv"
df = pd.read_csv(filename)

print("--- 1. THE RAW DATA ---")
# Let's look at the column we are analyzing: 'listed_in'
# Note: Netflix lists genres separated by commas (e.g., "Drama, Romance")
# For this basic dashboard, we treat "Drama, Romance" as its own unique category.
print(df['listed_in'].head())

print("\n--- 2. THE AGGREGATION ---")
# value_counts() does three things instantly:
# 1. Groups identical values.
# 2. Counts them.
# 3. Sorts them from High to Low.
genre_counts = df['listed_in'].value_counts()

# Let's see the full list size
print(f"Total unique genre combinations: {len(genre_counts)}")

print("\n--- 3. THE TOP 10 SLICE ---")
# We don't want to plot 500 items. It would be a mess.
# We slice off the top 10 using .head(10).
top_10_genres = genre_counts.head(10)

print("The Final Top 10 List:")
print(top_10_genres)

# 4. (OPTIONAL) ACCESSING THE DATA
# When we plot later, we will need X (Names) and Y (Numbers).
# In a pandas Series (which value_counts returns):
# - The Index = The Names (e.g., "Documentaries")
# - The Values = The Counts (e.g., 350)
print("\n--- DATA STRUCTURE ---")
print("X-Axis Labels (Index):")
print(top_10_genres.index.tolist())
print("Y-Axis Height (Values):")
print(top_10_genres.values)