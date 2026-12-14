import os
from pathlib import Path

import win32con
import win32gui

BUILTIN = {"notepad": "notepad.exe", "calculator": "calc.exe",
           "paint": "mspaint.exe", "file explorer": "explorer.exe"}
BLOCKED = ("powershell", "command prompt", "terminal", "registry", "uninstall")


def _shortcuts():
    for root in (os.environ["PROGRAMDATA"], os.environ["APPDATA"]):
        menu = Path(root) / "Microsoft" / "Windows" / "Start Menu"
        yield from menu.rglob("*.lnk")


def open_application(name: str) -> str:
    """Open an installed application.

    Args:
        name: Application name, for example notepad or chrome
    """
    wanted = name.lower().strip()
    if not wanted or any(word in wanted for word in BLOCKED):
        return "I am not allowed to open that."
    if wanted in BUILTIN:
        os.startfile(BUILTIN[wanted])
        return f"Opened {wanted}."
    matches = [s for s in _shortcuts()
               if wanted in s.stem.lower()
               and not any(word in s.stem.lower() for word in BLOCKED)]
    if not matches:
        return f"I could not find an application called {name}."
    best = min(matches, key=lambda s: len(s.stem))
    os.startfile(best)
    return f"Opened {best.stem}."


def close_application(name: str) -> str:
    """Close the windows of an open application.

    Args:
        name: Part of the window title, for example notepad
    """
    wanted = name.lower().strip()
    if len(wanted) < 3:
        return "Please say the full application name."
    found = []

    def check(hwnd, _):
        title = win32gui.GetWindowText(hwnd).lower()
        if win32gui.IsWindowVisible(hwnd) and wanted in title and "aadesh" not in title:
            found.append(hwnd)

    win32gui.EnumWindows(check, None)
    for hwnd in found:
        # A normal close, so "save your work?" prompts still appear
        win32gui.PostMessage(hwnd, win32con.WM_CLOSE, 0, 0)
    return f"Asked {len(found)} window(s) to close." if found else "No such window is open."
