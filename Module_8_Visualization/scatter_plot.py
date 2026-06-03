# --- THE SCATTER PLOT (VISUALIZING CHAOS) ---
import pandas as pd
import matplotlib.pyplot as plt

print("--- 1. LOADING & CLEANING DATA ---")
df = pd.read_csv("netflix_cleaned.csv")

# A. Filter for Movies only
movies_df = df[df['type'] == 'Movie'].copy()

# B. Remove rows with missing duration
movies_df = movies_df.dropna(subset=['duration'])

# C. Remove " min" and convert to Integer
movies_df['duration_clean'] = movies_df['duration'].str.replace(' min', '', regex=False)
movies_df['duration_int'] = movies_df['duration_clean'].astype(int)

print(f"Ready to plot {movies_df.shape[0]} movies.")

print("--- 2. CREATING THE SCATTER PLOT ---")

# Create Figure
plt.figure(figsize=(12, 6))

# Scatter Plot
plt.scatter(
    movies_df['release_year'],
    movies_df['duration_int'],
    alpha=0.5
)

# Labels
plt.title("Movie Duration by Year of Release")
plt.xlabel("Release Year")
plt.ylabel("Duration (Minutes)")

print("✅ Plot generated. Opening window...")

# Show Plot
plt.show()