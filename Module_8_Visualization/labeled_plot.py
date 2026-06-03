# --- ADDING TITLES & LABELS (THE CONTEXT) ---
import pandas as pd
import matplotlib.pyplot as plt

print("--- 1. PREPARING THE DATA ---")

# Load Data
df = pd.read_csv("netflix_cleaned.csv")

# Filter Movies
movies_df = df[df['type'] == 'Movie'].copy()

# Remove rows with missing duration
movies_df = movies_df.dropna(subset=['duration'])

# Convert duration to integer
movies_df['duration_int'] = (
    movies_df['duration']
    .str.replace(' min', '', regex=False)
    .astype(int)
)

# Group by Year to get the trend line
data_to_plot = movies_df.groupby('release_year')['duration_int'].mean()

print("--- 2. PLOTTING WITH CONTEXT ---")

plt.figure(figsize=(12, 6))

# Plot the line
plt.plot(data_to_plot.index, data_to_plot.values, color='red')

# Title
plt.title("Netflix Analysis: Are Movies Getting Shorter?", fontsize=16)

# Axis Labels
plt.xlabel("Year of Release", fontsize=12)
plt.ylabel("Average Duration (Minutes)", fontsize=12)

# Grid
plt.grid(True, linestyle='--', alpha=0.7)

print("✅ Chart generated with professional labels.")

plt.show()