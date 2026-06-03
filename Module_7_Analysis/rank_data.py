# --- THE VALUE_COUNTS POWERHOUSE ---
import pandas as pd

# 1. LOAD DATA
df = pd.read_csv("netflix_cleaned.csv")

print("--- 1. TOP PRODUCING COUNTRIES ---")
# The question: "Which country has the most content?"
# We apply .value_counts() to the 'country' column.
# By default, it sorts from Highest -> Lowest.
country_counts = df['country'].value_counts()

# Print the Top 5
print(country_counts.head(5))


print("\n--- 2. RATINGS DISTRIBUTION ---")
# The question: "What is the most common age rating?" (e.g., TV-MA vs PG-13)
rating_counts = df['rating'].value_counts()

print(rating_counts.head(5))


print("\n--- 3. ADVANCED: PERCENTAGES ---")
# Sometimes we don't want the raw number (e.g., 3000 movies).
# We want the Percentage (e.g., 34% of all content).
# We use the argument 'normalize=True'.
rating_percentages = df['rating'].value_counts(normalize=True)

print(rating_percentages.head(5))


print("\n--- 4. THE LIMITATION ---")
# Notice in 'country_counts' that "United States" is #1.
# But... "United States, United Kingdom" is counted as a separate category!
# value_counts() is exact. It does not split text automatically.
# (We will learn how to split text in advanced modules, but be aware of this!)
