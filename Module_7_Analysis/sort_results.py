# --- SORTING ANALYSIS RESULTS ---
import pandas as pd

# 1. LOAD DATA
df = pd.read_csv("netflix_cleaned.csv")

print("--- 1. THE RAW GROUPING (Unsorted by Count) ---")
# Let's count how many movies exist for each rating category.
# groupby('rating').size() groups them alphabetically (G, NC-17, PG, PG-13...).
rating_groups = df.groupby('rating').size()

print("Alphabetical Order (Default):")
print(rating_groups.head(5))
# Result: It starts with '66 min', '74 min' (bad data) or 'G', 'NC-17'.
# It is NOT showing us the most popular ratings first.

print("\n--- 2. SORTING: THE LEADERBOARD ---")
# We want the HIGHEST numbers at the top.
# This is "Descending" order (Big -> Small).
# We use .sort_values(ascending=False).

sorted_ratings = rating_groups.sort_values(ascending=False)

print("Ranked Order (Most Popular First):")
print(sorted_ratings.head(5))
# Result: Now 'TV-MA' and 'TV-14' should be at the top.

print("\n--- 3. SORTING BY YEAR (Ascending) ---")
# Let's verify the oldest movies.
# We sort the WHOLE dataframe by release_year (Small -> Big).
# By default, ascending=True, so we don't even need to type it.

oldest_movies = df.sort_values(by='release_year')

print("The Oldest Content on Netflix:")
print(oldest_movies[['title', 'release_year']].head(3))

print("\n--- 4. COMPLEX SORT (Multiple Columns) ---")
# Sort by Year (Newest first), THEN by Title (A-Z).
sorted_complex = df.sort_values(by=['release_year', 'title'], ascending=[False, True])

print("Newest Movies (Alphabetical):")
print(sorted_complex[['title', 'release_year']].head(3))
