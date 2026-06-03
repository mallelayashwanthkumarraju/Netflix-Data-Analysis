# --- VERTICAL VS. HORIZONTAL (THE LAYOUT) ---
import pandas as pd
import matplotlib.pyplot as plt

print("--- 1. PREPARE THE DATA ---")
df = pd.read_csv("netflix_cleaned.csv")
# Get the Top 10 Genres
top_10 = df['listed_in'].value_counts().head(10)

print("Top 10 Genres found. Plotting...")

# --- 2. THE VERTICAL PLOT (THE MISTAKE) ---
plt.figure(figsize=(10, 6))

# plt.bar(x, height) creates vertical columns.
# x = The Names (top_10.index)
# height = The Counts (top_10.values)
plt.bar(top_10.index, top_10.values, color='blue')

plt.title("Top 10 Netflix Genres (Vertical Layout)")
plt.xlabel("Genre Name")
plt.ylabel("Number of Titles")

print("⚠️ Warning: Look closely at the X-Axis labels below!")
plt.show()
