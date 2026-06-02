# --- FILE SYSTEM CHECK ---
import os # 'os' stands for Operating System. It handles file paths.

print("--- LOOKING FOR DATA ---")

# 1. DEFINE THE TARGET
filename = "netflix_titles.csv"

# 2. ASK THE OS TO FIND IT
# os.getcwd() = Get Current Working Directory (Where are we standing right now?)
current_folder = os.getcwd()
print(f"I am currently standing in: {current_folder}")

# 3. CHECK IF FILE EXISTS
file_exists = os.path.exists(filename)

if file_exists:
    print(f"✅ SUCCESS: Found '{filename}'!")
    # Let's check the size to make sure it's not empty
    size = os.path.getsize(filename)
    print(f"   File Size: {size} bytes")
    print("   You are ready to load this into Pandas.")
else:
    print(f"❌ ERROR: I cannot find '{filename}'.")
    print("   Did you drag and drop it into the EXACT same folder as this script?")
