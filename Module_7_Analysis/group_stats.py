# --- AGGREGATING DATA (COUNT & MEAN) ---
import pandas as pd

# 1. LOAD DATA
df = pd.read_csv("netflix_cleaned.csv")

print("--- 1. COUNTING BY YEAR ---")
# Question: How many movies were released each year?
# Logic: Group by Year -> Select the 'title' column -> Count the rows.

# We chain the commands together:
yearly_counts = df.groupby('release_year')['title'].count()

# Let's look at the last 10 years (The Streaming Era)
print("Content produced per year (Last 10 years):")
print(yearly_counts.tail(10))

print("\n--- 2. IDENTIFYING THE PEAK ---")
# We can sort this result to find the "Winner" (Highest output year).
# We will learn formal sorting in the next topic, but idxmax() is a quick shortcut.
# idxmax() tells us the Index Label (Year) that has the Maximum value.
peak_year = yearly_counts.idxmax()
peak_value = yearly_counts.max()

print(f"🏆 The busiest year for content was: {peak_year}")
print(f"📊 Total Movies/Shows released that year: {peak_value}")

print("\n--- 3. AGGREGATING MULTIPLE COLUMNS (MEAN?) ---")
# Question: What if we want the Average?
# Note: You can only calculate the Mean of NUMBERS.
# Our 'netflix_cleaned.csv' mostly has text. 'release_year' is a number.
# Let's calculate the average release year for each 'type' (Movie vs TV Show).
# This tells us if TV Shows are generally "newer" than Movies.

avg_year_by_type = df.groupby('type')['release_year'].mean()
print("Average Release Year by Type:")
print(avg_year_by_type)

# Interpretation:
# If Movies = 2013 and TV Shows = 2016, it means TV Shows are a newer trend on Netflix.
