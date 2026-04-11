from platform import system
from datetime import datetime
from tkinter.filedialog import askopenfilename
from os import remove

def label_note_w_date() -> str:
    """
    return date. e.g. 9-mar-2026-2144.
    TODO: add an incremental thing while processing
    """
    if system() == "Windows":
        date = datetime.now().strftime("%#d-%#b-%Y-%H%M-%S").lower()
    else:
        date = datetime.now().strftime("%-d-%-b-%Y-%H%M-%S").lower()
    return date

def rewrite_file(filename, data: list[str]) -> None:
    '''rewrite existing file else create new one'''
    with open(filename, "w") as f:
        f.write("\n".join(data))

def open_and_file(action: str) -> list[str] | None:
    """open and commit action on file. arg action: 
    'read' to get file contents in form of v.typed_out unless no file selected. 'delete' to delete file."""
    filename = askopenfilename(title="select note to open", filetypes=[("text files", "*.txt")], initialdir="/total_notes/")
    
    if not filename.strip(): return None

    if action == "read": 
        with open(filename, "r") as f: return f.read().split("\n") # in the format of v.typed_out
    elif action == "delete":
        remove(filename)