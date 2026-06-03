# --- SAVING THE MASTERPIECE (EXPORTING IMAGES) ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. SETUP & DATA
sns.set_style("whitegrid")

df = pd.read_csv("netflix_cleaned.csv")

# Filter movies
movies_df = df[df['type'] == 'Movie'].copy()

# Remove rows with missing duration
movies_df = movies_df.dropna(subset=['duration'])

# Convert duration to integer
movies_df['duration_int'] = (
    movies_df['duration']
    .str.replace(' min', '', regex=False)
    .astype(int)
)

# Group by year
data = movies_df.groupby('release_year')['duration_int'].mean()

# 2. PLOTTING
plt.figure(figsize=(12, 6))

plt.plot(
    data.index,
    data.values,
    color='darkblue',
    linewidth=3
)

plt.title("Netflix Movie Duration Trend (2000-2021)", fontsize=16)
plt.xlabel("Release Year")
plt.ylabel("Minutes")

plt.xlim(2000, 2021)
plt.ylim(80, 110)

# 3. EXPORT
print("📸 Taking snapshot...")

plt.savefig(
    "netflix_duration_trend.png",
    dpi=300,
    bbox_inches='tight'
)

print("✅ Image saved: netflix_duration_trend.png")

# Optional: Display the chart too
plt.show()