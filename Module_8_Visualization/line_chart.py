# --- THE LINE CHART (VISUALIZING TRENDS) ---
import pandas as pd
import matplotlib.pyplot as plt

print("--- 1. PREPARING THE DATA ---")
df = pd.read_csv("netflix_cleaned.csv")

# A. Clean the Data
movies_df = df[df['type'] == 'Movie'].copy()

# Remove rows with missing duration
movies_df = movies_df.dropna(subset=['duration'])

# Remove " min" and convert to integer
movies_df['duration_clean'] = movies_df['duration'].str.replace(' min', '', regex=False)
movies_df['duration_int'] = movies_df['duration_clean'].astype(int)

# B. Aggregate Data
averages_by_year = movies_df.groupby('release_year')['duration_int'].mean()

print("Data aggregated. Preview:")
print(averages_by_year.tail(5))

print("--- 2. DRAWING THE LINE ---")

plt.figure(figsize=(12, 6))

plt.plot(
    averages_by_year.index,
    averages_by_year.values,
    color='red',
    linewidth=2
)

plt.title("Average Movie Duration Over Time")
plt.xlabel("Release Year")
plt.ylabel("Average Duration (Minutes)")
plt.grid(True)

print("✅ Line chart generated. Opening window...")
plt.show()