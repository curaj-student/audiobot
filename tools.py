import subprocess
import time
import pyautogui


def write_notepad(text: str):
    subprocess.Popen("notepad.exe")

    time.sleep(2)

    pyautogui.write(text, interval=0.03)

    pyautogui.hotkey("ctrl", "s")

    time.sleep(1)

    pyautogui.write(r"C:\Users\Public\note.txt")

    pyautogui.press("enter")