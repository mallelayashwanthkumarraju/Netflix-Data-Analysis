# --- FINAL PROJECT: THE 'TOP PRODUCER' REPORT ---
import pandas as pd

print("--- GENERATING REPORT... ---")

# 1. LOAD DATA
df = pd.read_csv("netflix_cleaned.csv")

# 2. PERFORM ANALYSIS (The "Heavy Lifting")
# We want to know: Which country produced the most content?

# A. Count content per country
country_counts = df['country'].value_counts()

# B. Select the Top 5 Winners
top_5 = country_counts.head(5)

# C. Calculate a Percentage for the #1 Winner (Context)
total_content = df.shape[0]
winner_count = top_5.iloc[0] # The first number in the list
winner_name = top_5.index[0] # The name of the first country
winner_percent = (winner_count / total_content) * 100

# 3. GENERATE THE REPORT TEXT
# We construct a professional string of text using f-strings.
report_text = f"""
========================================
NETFLIX DATA ANALYSIS REPORT
========================================
Total Content Analyzed: {total_content} items

--- TOP 5 PRODUCING COUNTRIES ---
{top_5.to_string()}

--- INSIGHTS ---
The #1 producer is {winner_name}.
They contributed {winner_count} titles.
This represents {winner_percent:.2f}% of the entire catalog.
========================================
"""

# 4. EXPORT TO FILE
# We open a new text file in 'write' mode ('w') and save our report.
output_filename = "final_report.txt"

with open(output_filename, "w", encoding="utf-8") as f:
    f.write(report_text)

print(report_text) # Show it on screen too
print(f"✅ Report successfully saved to: {output_filename}")
