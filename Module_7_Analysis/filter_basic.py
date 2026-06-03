# --- BOOLEAN INDEXING BASICS ---
import pandas as pd

# 1. LOAD THE EVIDENCE
df = pd.read_csv("netflix_cleaned.csv")

print("--- 1. THE RAW DATA ---")
print(f"Total Content: {df.shape[0]}")
# Shows a mix of 'Movie' and 'TV Show'
print(df['type'].head()) 

print("\n--- 2. CREATING THE FILTER (The Mask) ---")
# This step does NOT filter the data yet.
# It asks a True/False question to every row: "Is your type equal to 'Movie'?"
# Result: A long list of True, False, True, False...
is_movie = df['type'] == "Movie"

# Let's print the mask to see what it looks like
print("The Boolean Mask (First 5):")
print(is_movie.head())

print("\n--- 3. APPLYING THE FILTER ---")
# We put the mask INSIDE the dataframe brackets: df[ mask ]
# Python keeps rows where mask is True, and hides rows where mask is False.
movies_only = df[is_movie]

print(f"Movies Found: {movies_only.shape[0]}")
print("Proof (First 5 'type' values):")
print(movies_only['type'].head())

print("\n--- 4. THE INVERSE (TV Shows) ---")
# We can filter for the opposite easily
tv_shows = df[df['type'] == "TV Show"]
print(f"TV Shows Found: {tv_shows.shape[0]}")
