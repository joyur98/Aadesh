import time
from datetime import datetime

import pyautogui
import win32gui

import config

pyautogui.FAILSAFE = True  # move the mouse to a screen corner to stop

KEYS = {"enter", "tab", "escape", "backspace", "space", "up", "down",
        "left", "right", "ctrl+a", "ctrl+c", "ctrl+v", "ctrl+s", "ctrl+z"}
TERMINALS = {"ConsoleWindowClass", "CASCADIA_HOSTING_WINDOW_CLASS"}


def _check_window():
    time.sleep(3)  # time to click on the window you want
    hwnd = win32gui.GetForegroundWindow()
    if (win32gui.GetClassName(hwnd) in TERMINALS
            or win32gui.GetWindowText(hwnd) == "Run"):
        raise ValueError("I will not type into a terminal or the Run box.")


def type_text(text: str) -> str:
    """Type text into the active window.

    Args:
        text: The exact words to type
    """
    _check_window()
    pyautogui.write(text.replace("\n", " "), interval=0.02)
    return "Typed the text."


def press_key(key: str) -> str:
    """Press one key or shortcut.

    Args:
        key: One of enter, tab, escape, backspace, space, up, down, left, right, ctrl+a, ctrl+c, ctrl+v, ctrl+s, ctrl+z
    """
    key = key.lower().replace(" ", "")
    if key not in KEYS:
        return "I am not allowed to press that key."
    _check_window()
    pyautogui.hotkey(*key.split("+"))
    return f"Pressed {key}."


def take_screenshot() -> str:
    """Take a screenshot and save it on the desktop."""
    name = f"screenshot_{datetime.now():%Y%m%d_%H%M%S}.png"
    pyautogui.screenshot().save(config.FOLDERS["desktop"] / name)
    return f"Saved {name} on the desktop."
