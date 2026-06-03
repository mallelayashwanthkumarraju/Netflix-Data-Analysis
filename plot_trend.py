# --- FINAL PROJECT: THE 'SHRINKING MOVIE' EVIDENCE ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("--- 1. SETTING THE STYLE ---")
sns.set_style("darkgrid")
sns.set_context("talk")

print("--- 2. PREPARING THE DATA ---")

# Load Data
df = pd.read_csv("netflix_cleaned.csv")

# Filter Movies Only
movies_df = df[df['type'] == 'Movie'].copy()

# Remove rows with missing durations
movies_df = movies_df.dropna(subset=['duration'])

# Convert "90 min" -> 90
movies_df['duration_int'] = (
    movies_df['duration']
    .str.replace(' min', '', regex=False)
    .astype(int)
)

# Calculate average duration by release year
trend_data = movies_df.groupby('release_year')['duration_int'].mean()

print(f"Data ready. Analyzing {trend_data.shape[0]} years of history.")

print("--- 3. PAINTING THE CHART ---")

plt.figure(figsize=(12, 6))

plt.plot(
    trend_data.index,
    trend_data.values,
    color='#E50914',
    linewidth=3,
    label='Avg Duration'
)

plt.title(
    "The 'Shrinking Movie' Phenomenon (2000-2021)",
    fontsize=18,
    fontweight='bold'
)

plt.xlabel("Year of Release", fontsize=14)
plt.ylabel("Average Length (Minutes)", fontsize=14)

plt.xlim(2000, 2021)
plt.ylim(80, 110)

plt.xticks(range(2000, 2022, 2), rotation=45)

plt.legend()

# Prevent label cutoff
plt.tight_layout()

print("--- 4. SAVING THE EVIDENCE ---")

output_filename = "netflix_trend_final.png"

plt.savefig(
    output_filename,
    dpi=300,
    bbox_inches='tight'
)

print(f"✅ Exhibit A saved to: {output_filename}")
print("   Open the file to see the verdict!")

plt.show()