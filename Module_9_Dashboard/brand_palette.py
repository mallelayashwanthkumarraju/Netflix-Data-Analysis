# --- COLOR THEORY & BRANDING (PALETTES) ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. SETUP
sns.set_style("whitegrid") # Clean background

# 2. DATA PREP
df = pd.read_csv("netflix_cleaned.csv")
top_10 = df['listed_in'].value_counts().head(10)

# Convert to DataFrame
data_to_plot = top_10.reset_index(name='Count')
data_to_plot.columns = ['Genre', 'Count']

print("Data ready. Applying Brand Palette...")

# 3. THE BRANDED PLOT
plt.figure(figsize=(10, 6))

# sns.barplot with PALETTE
# palette="Reds_r" -> "Reds" is the color family. "_r" reverses it.
# This makes the top bar (Winner) Dark Red, and the bottom bar (10th) Light Pink.
sns.barplot(x='Count', y='Genre', data=data_to_plot, palette='Reds_r')

# 4. LABELS
plt.title("Top 10 Netflix Genres (Branded)", fontsize=16, fontweight='bold', color='black')
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

# OPTIONAL: Changing the axis text color to match the theme
plt.xticks(color='gray')
plt.yticks(color='gray')

print("✅ Chart generated with Netflix Red gradient.")
plt.show()