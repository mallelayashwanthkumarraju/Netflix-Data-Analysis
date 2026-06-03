# --- FILTERING WITH LOGICAL OPERATORS (AND / OR) ---
import pandas as pd

# 1. LOAD DATA
df = pd.read_csv("netflix_cleaned.csv")

print("--- 1. THE 'AND' OPERATOR (&) ---")
# Scenario: We want movies released specifically in 2021.
# Logic: (Type is Movie) AND (Year is 2021)
# Note: We use the ampersand symbol '&' for AND.

recent_movies = df[ (df['type'] == "Movie") & (df['release_year'] == 2021) ]

print(f"Movies released in 2021: {recent_movies.shape[0]}")
print(recent_movies.head(3))


print("\n--- 2. THE 'OR' OPERATOR (|) ---")
# Scenario: We want content from either the USA or India.
# Logic: (Country is USA) OR (Country is India)
# Note: We use the pipe symbol '|' for OR. (It's usually Shift + Backslash key)

usa_or_india = df[ (df['country'] == "United States") | (df['country'] == "India") ]

print(f"Content from USA or India: {usa_or_india.shape[0]}")
# Let's check the country column to prove it worked
print(usa_or_india['country'].value_counts().head())


print("\n--- 3. THE COMPLEX FILTER (AND + OR) ---")
# Scenario: American Movies (Type=Movie AND Country=USA)
american_movies = df[ (df['type'] == "Movie") & (df['country'] == "United States") ]

print(f"American Movies found: {american_movies.shape[0]}")
