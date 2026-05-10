# Import the time library to add pauses for dramatic effect
import time

# Define a dictionary: Key = UI Part, Value = What it does
# Think of a dictionary like a real dictionary: Word -> Definition
ui_components = {
    "Activity Bar": "Far left icons. Switches modes (Search, Git, Extensions).",
    "Explorer": "The file tree next to the activity bar. Your navigation map.",
    "Editor Group": "The main center screen. Where you type code.",
    "Status Bar": "The bottom blue strip. Shows line numbers and Python version.",
    "Terminal": "The panel at the bottom. Where code output appears."
}

print("--- STARTING COCKPIT TOUR ---")

# A 'for loop' that goes through our dictionary items one by one
# 'part' is the name, 'desc' is the description
for part, desc in ui_components.items():
    print(f"🔍 Locating: {part}...")
    time.sleep(0.5) # Pause for 1 second to let you look for it on your screen
    print(f"   -> DEFINITION: {desc}")
    print("-" * 100) # Prints a separator line

print("--- TOUR COMPLETE ---")