# --- REMOVING "CHART JUNK" (THE CLEAN UP) ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. SETUP
sns.set_style("white") # Let's try 'white' (no grid) for maximum minimalism
df = pd.read_csv("netflix_cleaned.csv")

# 2. DATA PREP
top_10 = df['listed_in'].value_counts().head(10)
data_to_plot = top_10.reset_index(name='Count')
data_to_plot.columns = ['Genre', 'Count']

print("Data ready. Applying minimalism...")

# 3. PLOTTING
plt.figure(figsize=(10, 6))
ax = sns.barplot(x='Count', y='Genre', data=data_to_plot, palette='Reds_r')

# Add Labels
ax.bar_label(ax.containers[0], fmt='%d', padding=3, fontweight='bold')

# Titles
plt.title("Top 10 Netflix Genres (Minimalist)", fontsize=16, loc='left')
plt.xlabel("") # Removing the X-axis label because the numbers are obvious
plt.ylabel("") # Removing the Y-axis label because "Documentaries" is obviously a Genre

# 4. THE CLEAN UP (DESPINE)
# By default, despine() removes the Top and Right spines.
# We will go further: Remove the Left and Bottom too!
sns.despine(left=True, bottom=True)

# 5. REMOVE TICKS (Optional)
# Since we have direct data labels (e.g., "342"), we don't need the axis numbers at the bottom.
# This removes the x-axis numbers entirely.
plt.xticks([]) 
# plt.yticks(fontsize=12) # Keep the genre names readable

print("✅ Chart generated. Look at how open it feels!")
plt.show()
