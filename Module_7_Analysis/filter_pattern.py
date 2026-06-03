# --- FILTERING BY TEXT PATTERNS (SEARCH BAR) ---
import pandas as pd

# 1. LOAD DATA
df = pd.read_csv("netflix_cleaned.csv")

print("--- 1. BASIC SEARCH: 'Love' ---")
# We want any title that contains the word "Love".
# Note: We must use the .str accessor to unlock string methods.
love_mask = df['title'].str.contains("Love")

love_movies = df[love_mask]
print(f"Titles containing 'Love': {love_movies.shape[0]}")
print(love_movies['title'].head())

print("\n--- 2. CASE INSENSITIVE SEARCH ---")
# Problem: The search above misses "love" (lowercase) or "LOVE" (caps).
# Fix: Add the argument 'case=False'.
# This makes "Love", "love", and "LOVE" all match.
love_all_mask = df['title'].str.contains("Love", case=False)

love_all_movies = df[love_all_mask]
print(f"Titles containing 'Love' (Any Case): {love_all_movies.shape[0]}")
# You should see a higher number here!

print("\n--- 3. FIXING THE 'NaN' CRASH ---")
# Sometimes a column has missing values (NaN).
# If you ask "Does NaN contain 'Love'?", Python panics and crashes.
# Fix: Add 'na=False'. This tells Python: "If the value is empty, just treat it as False."
safe_search = df['title'].str.contains("Love", case=False, na=False)

print("Safe search complete.")

print("\n--- 4. REAL WORLD: FINDING 'USA' COLLABS ---")
# Exact match failed for "United States, Canada".
# .contains solves this.
usa_mask = df['country'].str.contains("United States", case=False, na=False)
usa_content = df[usa_mask]

print(f"Content from USA (including collaborations): {usa_content.shape[0]}")
