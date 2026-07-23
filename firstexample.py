import subprocess
import time
import pyautogui

# Open Notepad (Windows)
subprocess.Popen("notepad.exe")

# Wait for Notepad to open
time.sleep(2)

# Type text
pyautogui.write("Hello World!", interval=0.05)

pyautogui.press("enter")

pyautogui.write("This text was written automatically.", interval=0.05)

# Save the file (Ctrl + S)
pyautogui.hotkey("ctrl", "s")

time.sleep(1)

# Type the filename
pyautogui.write(r"C:\Users\Admin\Downloads\hello_world.txt", interval=0.05)

# Press Enter
pyautogui.press("enter")

# If prompted to replace an existing file, press Left then Enter
# (comment these lines if you don't want overwrite behavior)
time.sleep(1)
pyautogui.press("left")
pyautogui.press("enter")
