# --- PREPARING THE CANVAS (MATPLOTLIB BASICS) ---
import matplotlib.pyplot as plt

print("--- INITIALIZING GRAPHICS ENGINE ---")

# 1. CREATE THE FIGURE (The Canvas)
# figsize=(Width, Height) in inches.
# dpi=100 controls the resolution (Dots Per Inch).
# We are creating a "Widescreen" canvas (10 inches wide, 6 inches tall).
plt.figure(figsize=(10, 6), dpi=100)

# 2. ADD A TITLE (Optional, just so it's not empty)
plt.title("My Empty Canvas - Ready for Data")

# 3. ADD AXIS LABELS
plt.xlabel("This will be the X-Axis (e.g., Year)")
plt.ylabel("This will be the Y-Axis (e.g., Duration)")

print("✅ Canvas created in memory.")
print("🚀 Launching Viewer Window... (Check your taskbar!)")

# 4. SHOW THE PLOT (The Reveal)
# This command pauses the Python script and opens a popup window.
# The script will NOT finish until you close that popup window.
plt.show()

print("✅ Window closed. Script finished.")
