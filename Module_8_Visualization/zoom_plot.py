# --- FORMATTING AXES (TICKS & LIMITS) ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. SETUP & DATA
sns.set_style("darkgrid")

df = pd.read_csv("netflix_cleaned.csv")

# Clean and Group
movies_df = df[df['type'] == 'Movie'].copy()

# Remove rows with missing duration
movies_df = movies_df.dropna(subset=['duration'])

# Convert duration to integer
movies_df['duration_int'] = (
    movies_df['duration']
    .str.replace(' min', '', regex=False)
    .astype(int)
)

data = movies_df.groupby('release_year')['duration_int'].mean()

# 2. PLOTTING
plt.figure(figsize=(12, 6))

plt.plot(
    data.index,
    data.values,
    color='#E50914',
    linewidth=3
)

plt.title("Movie Duration Trend (Modern Era)", fontsize=16)
plt.xlabel("Year")
plt.ylabel("Minutes")

# 3. SETTING LIMITS
plt.xlim(2000, 2021)
plt.ylim(60, 120)

# 4. CUSTOMIZING TICKS
plt.xticks(range(2000, 2022, 1), rotation=45)
plt.yticks([60, 75, 90, 105, 120])

# Prevent label cutoff
plt.tight_layout()

print("✅ Chart generated with custom zoom and ticks.")

plt.show()