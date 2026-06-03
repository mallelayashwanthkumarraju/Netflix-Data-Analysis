# --- FIXING THE SORT ORDER (THE RANKING) ---
import pandas as pd
import matplotlib.pyplot as plt

print("--- 1. DATA PREP (THE FLIP) ---")
df = pd.read_csv("netflix_cleaned.csv")

# Step A: Get the Top 10 normally (Big -> Small)
top_10 = df['listed_in'].value_counts().head(10)

print("Original Order (Winner First):")
print(top_10.head(3)) 
# Output: #1 is first.

# Step B: Reverse the order for Plotting (Small -> Big)
# ascending=True puts the smallest numbers first.
# This ensures the "Smallest" bar is plotted at Y=0 (Bottom).
top_10_flipped = top_10.sort_values(ascending=True)

print("\nFlipped Order (Winner Last):")
print(top_10_flipped.head(3))
# Output: #10 is first.

print("\n--- 2. PLOTTING ---")
plt.figure(figsize=(10, 6))

# Plot the flipped data
plt.barh(top_10_flipped.index, top_10_flipped.values, color='green')

plt.title("Top 10 Netflix Genres (Correctly Ranked)")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

# Optional: Add gridlines to make it easier to read
plt.grid(axis='x', linestyle='--', alpha=0.7)

print("✅ Chart generated. Winner should be at the TOP.")
plt.show()
