# --- SEABORN INTEGRATION (sns.barplot) ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. SETUP
sns.set_style("whitegrid") # Clean background

# 2. DATA PREP
df = pd.read_csv("netflix_cleaned.csv")
top_10 = df['listed_in'].value_counts().head(10)

# Convert Series to DataFrame for Seaborn
# This creates a clean table with columns: 'Genre' and 'Count'
# name='Count' renames the values column.
data_to_plot = top_10.reset_index(name='Count')
data_to_plot.columns = ['Genre', 'Count'] # Rename columns explicitly

print("Data ready for Seaborn:")
print(data_to_plot.head(3))

# 3. THE SEABORN PLOT
plt.figure(figsize=(10, 6))

# sns.barplot(x=..., y=..., data=...)
# - x='Count': The numbers go on the horizontal axis (Width).
# - y='Genre': The names go on the vertical axis.
# - data=data_to_plot: The DataFrame we created.
# - color='b': A nice default blue (Seaborn handles the shade).
sns.barplot(x='Count', y='Genre', data=data_to_plot, color='royalblue')

# 4. LABELS
plt.title("Top 10 Netflix Genres (Seaborn Edition)", fontsize=16)
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

print("✅ Chart generated. Notice the cleaner look!")
plt.show()
