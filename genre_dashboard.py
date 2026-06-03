# --- FINAL PROJECT: THE 'TOP 10 GENRES' DASHBOARD ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("--- 1. SETTING THE STAGE ---")
# Set the aesthetic style to 'white' (Minimalist, no background grid)
sns.set_style("white")
# Set the context to 'talk' (Larger fonts for presentations)
sns.set_context("talk")

print("--- 2. DATA AGGREGATION ---")
# Load Data
df = pd.read_csv("netflix_cleaned.csv")

# A. Count the Genres (Value Counts)
# B. Slice the Top 10 (Head)
top_10 = df['listed_in'].value_counts().head(10)

# C. Prepare for Seaborn (Convert to DataFrame)
# We reset_index so we have two clean columns: 'Genre' and 'Count'
data_to_plot = top_10.reset_index(name='Count')
data_to_plot.columns = ['Genre', 'Count']

print(f"Top 10 Genres Identified. Winner: {data_to_plot.iloc[0]['Genre']}")

print("--- 3. BUILDING THE DASHBOARD ---")
# Initialize the Figure
plt.figure(figsize=(12, 8))

# A. The Plot (Horizontal Bar)
# We use 'Reds_r' to give the "Netflix Brand" look (Dark Red = #1)
ax = sns.barplot(x='Count', y='Genre', data=data_to_plot, palette='Reds_r')

# B. Data Labels (The Price Tags)
# fmt='%d' means Integer (no decimals)
# padding=5 gives the text some breathing room
ax.bar_label(ax.containers[0], fmt='%d', padding=5, fontweight='bold')

# C. Typography (Titles & Axes)
# loc='left' aligns the title to the left (Modern Style)
plt.title("Netflix Content Strategy: The Top 10 Genres", fontsize=20, fontweight='bold', loc='left', pad=20)
plt.xlabel("Total Number of Titles", fontsize=12, color='gray')
plt.ylabel("") # Hide Y-label because the names are self-explanatory

# D. The Clean Up (Despine)
# Remove the Top, Right, Bottom, and Left borders for a floating look
sns.despine(left=True, bottom=True, right=True, top=True)

# E. Final Polish
# Remove X-axis numbers (Ticks) since we already have direct labels
plt.xticks([])

print("--- 4. EXPORTING ---")
output_filename = "genre_dashboard.png"

# Save as high-resolution PNG (300 dpi) with tight bounding box
plt.savefig(output_filename, dpi=300, bbox_inches='tight')

print(f"✅ Dashboard generated successfully: {output_filename}")
