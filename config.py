from pathlib import Path
from win32com.shell import shell, shellcon

MODEL = "qwen3:4b"
PROMPT = (
    "You control a Windows computer through the given functions. "
    "Call a function for every action request. To open a file, first call "
    "search_files, then open_file with a path from the results. "
    "Never invent a path. If no function fits, say you cannot do it. "
    "Reply in one short sentence."
)


def _known(folder_id):
    # Asks Windows for the real folder, even if OneDrive moved it
    return Path(shell.SHGetKnownFolderPath(folder_id))


FOLDERS = {
    "desktop": _known(shellcon.FOLDERID_Desktop),
    "documents": _known(shellcon.FOLDERID_Documents),
    "downloads": _known(shellcon.FOLDERID_Downloads),
}

# Only these file types can be opened or created
SAFE_TYPES = {".txt", ".md", ".pdf", ".docx", ".pptx", ".xlsx", ".csv",
              ".png", ".jpg", ".jpeg", ".mp3", ".mp4"}
