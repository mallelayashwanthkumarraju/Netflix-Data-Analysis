# --- THE HARD WAY (Standard Python) ---
# We are trying to analyze data WITHOUT using Pandas.

# 1. SETUP
# We must use the built-in 'csv' library. It's okay, but basic.
import csv
from pathlib import Path

# 2. READING THE FILE
# We have to manually open the file connection.
# 'r' stands for 'Read Mode'.
print("--- READING CSV THE HARD WAY ---")

data_path = Path(__file__).parent / 'test_data.csv'
with open(data_path, 'r', encoding='utf-8') as file:
    # We create a 'reader' tool to look at the file
    reader = csv.reader(file)
    
    # We have to loop through every single row manually.
    for row in reader:
        # 'row' is just a list of strings: ['Stranger Things', '2016', '8.7']
        print(row)
        
        # THE PROBLEM:
        # Try to calculate the average rating? You can't directly.
        # You would have to:
        # 1. Grab index [2] -> '8.7'
        # 2. Convert string '8.7' to float 8.7
        # 3. Add it to a running total
        # 4. Divide by count.
        
        # It's a lot of code for a simple math problem!

print("\n--- CONCLUSION ---")
print("This output is just a list of text strings.")
print("We cannot easily filter for 'Year > 2018' or calculate averages.")
print("We need a better tool.")
