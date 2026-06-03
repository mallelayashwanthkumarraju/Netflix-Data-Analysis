# --- INTRODUCTION TO SEABORN (THE STYLE UPGRADE) ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- 1. THE SEABORN UPGRADE ---
sns.set_style("darkgrid")
sns.set_context("talk")

print("--- 2. DATA PREP (Standard) ---")

df = pd.read_csv("netflix_cleaned.csv")

# Filter Movies
movies_df = df[df['type'] == 'Movie'].copy()

# Remove rows with missing durations
movies_df = movies_df.dropna(subset=['duration'])

# Convert duration to integer
movies_df['duration_int'] = (
    movies_df['duration']
    .str.replace(' min', '', regex=False)
    .astype(int)
)

# Group by release year and calculate average duration
data_to_plot = movies_df.groupby('release_year')['duration_int'].mean()

print("--- 3. PLOTTING ---")

plt.figure(figsize=(12, 6))

plt.plot(
    data_to_plot.index,
    data_to_plot.values,
    color='#E50914',
    linewidth=3
)

plt.title("Netflix Movie Duration Trend (Seaborn Style)", fontsize=18)
plt.xlabel("Release Year")
plt.ylabel("Avg Duration (Minutes)")

print("✅ Professional chart generated.")

plt.show()