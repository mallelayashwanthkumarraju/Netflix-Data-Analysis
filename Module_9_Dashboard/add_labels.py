# --- ANNOTATING BARS (DATA LABELS) ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. SETUP
sns.set_style("whitegrid")
df = pd.read_csv("netflix_cleaned.csv")

# 2. DATA PREP (Top 10)
top_10 = df['listed_in'].value_counts().head(10)
data_to_plot = top_10.reset_index(name='Count')
data_to_plot.columns = ['Genre', 'Count']

print("Data ready. plotting with labels...")

# 3. PLOTTING (Capturing the Axes)
plt.figure(figsize=(10, 6))

# We assign the plot to a variable named 'ax'
# This 'ax' represents the box where the drawing happens.
ax = sns.barplot(x='Count', y='Genre', data=data_to_plot, palette='Reds_r')

# 4. THE MAGIC: AUTOMATIC ANNOTATION
# Matplotlib (v3.4+) has a built-in helper for this.
# ax.containers[0] is the list of the 10 bars we just drew.
# ax.bar_label(...) automatically reads the width of each bar and writes it as text.
# fmt='%d' ensures it prints as an Integer (342), not a decimal (342.0).
# padding=3 adds 3 pixels of space so the text doesn't touch the bar.
ax.bar_label(ax.containers[0], fmt='%d', padding=3, color='black', fontweight='bold')

# 5. LABELS & TITLES
plt.title("Top 10 Netflix Genres (with Data Labels)", fontsize=16)
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

# Optional: Extend the X-axis limit slightly so the text labels fit
# If the bar hits the edge of the chart, the text might get cut off.
plt.xlim(0, 400) 

print("✅ Chart generated with exact numbers.")
plt.show()
