import os
from pathlib import Path

import config


def _inside(path):
    """Return the full path, or refuse if it is outside the allowed folders."""
    full = Path(path).resolve()
    if any(full.is_relative_to(f.resolve()) for f in config.FOLDERS.values()):
        return full
    raise ValueError("That location is not allowed.")


def _clean(name):
    name = name.strip()
    if name in ("", ".", "..") or any(c in name for c in '\\/:*?"<>|'):
        raise ValueError("That name is not allowed.")
    return name


def _folder(folder):
    key = folder.lower().strip()
    if key not in config.FOLDERS:
        raise ValueError("Use desktop, documents or downloads.")
    return config.FOLDERS[key]


def search_files(query: str) -> str:
    """Search for files and folders by name.

    Args:
        query: Words from the name, without the word "file" or "folder"
    """
    words = query.lower().split()
    if not words:
        return "Nothing to search for."
    found = []
    for root in config.FOLDERS.values():
        for current, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for name in dirs + files:
                plain = name.lower().replace("_", " ").replace("-", " ")
                if all(w in plain for w in words):
                    found.append(str(Path(current) / name))
                    if len(found) == 10:
                        return "\n".join(found)
    return "\n".join(found) or "No matching file found."


def open_file(path: str) -> str:
    """Open a file or folder.

    Args:
        path: Full path returned by search_files
    """
    full = _inside(path)
    if not full.exists():
        return "That file does not exist."
    if full.is_file() and full.suffix.lower() not in config.SAFE_TYPES:
        return "I am not allowed to open that type of file."
    os.startfile(full)
    return f"Opened {full.name}."


def create_folder(folder: str, name: str) -> str:
    """Create a new folder.

    Args:
        folder: desktop, documents or downloads
        name: Name of the new folder
    """
    target = _inside(_folder(folder) / _clean(name))
    if target.exists():
        return "That already exists."
    target.mkdir()
    return f"Created folder {target.name}."


def create_file(folder: str, name: str) -> str:
    """Create a new empty file.

    Args:
        folder: desktop, documents or downloads
        name: File name with extension, for example notes.txt
    """
    target = _inside(_folder(folder) / _clean(name))
    if target.suffix.lower() not in {".txt", ".md", ".csv"}:
        return "I can only create .txt, .md or .csv files."
    if target.exists():
        return "That already exists."
    target.touch()
    return f"Created {target.name}."


def rename_file(path: str, new_name: str) -> str:
    """Rename a file or folder.

    Args:
        path: Full path returned by search_files
        new_name: New name only, without a folder path
    """
    old = _inside(path)
    new = _inside(old.parent / _clean(new_name))
    if not old.exists():
        return "That file does not exist."
    if old in [f.resolve() for f in config.FOLDERS.values()]:
        return "I will not rename that folder."
    if old.is_file() and not new.suffix:
        new = new.with_name(new.name + old.suffix)
    if old.is_file() and new.suffix.lower() != old.suffix.lower():
        return "I will not change the file type."
    if new.exists():
        return "A file with that name already exists."
    old.rename(new)
    return f"Renamed to {new.name}."
