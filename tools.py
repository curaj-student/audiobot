import subprocess
import time
import pyautogui


def open_application(application: str):
    subprocess.Popen(application)
    time.sleep(2)


def type_text(text: str):
    pyautogui.write(text, interval=0.03)


def press_key(key: str):
    pyautogui.press(key)


def hotkey(keys: list):
    pyautogui.hotkey(*keys)


def wait(seconds: float):
    time.sleep(seconds)