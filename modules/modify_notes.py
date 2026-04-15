""" some functions for scenes.Values.note_write """

from platform import system
from datetime import datetime
from tkinter.filedialog import askopenfilename
from tkinter.simpledialog import askstring
from tkinter.messagebox import showwarning
from os import remove, replace

notes_root = "total_notes/"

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

def open_and_file(action: str, curr_note_=None) -> str | None:
    """open and commit action on file. arg action: 
    'read' to get file contents in form of v.typed_out unless no file selected. 'delete' to delete file"""

    filename = askopenfilename(title="select note to open", filetypes=[("text files", "*.txt")], initialdir=f"/{notes_root}", initialfile=f"{curr_note_}.txt")
    
    if "/" in filename: filename = filename.rsplit("/", 1)[1] # only the name of the file
    if not filename.strip(): return curr_note_ # handle filenotfound

    if action == "read": 
        return filename # file.read() external
    elif action == "delete":
        remove(notes_root + filename)

def rewrite_file(filename, data: list[str]) -> None:
    '''rewrite existing file else create new one'''
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(data))

def ask_rename_file(filename, content) -> str:
    """ ask for new filename but also return the filename inputted, 
    unless invalid/empty then return original filename passed.
    content arg: save before rename in case filenotfound"""
    new_filename = askstring(title="rename note", prompt="enter unique filename", initialvalue=filename)
    if new_filename == None: new_filename = "" # TODO: tkinter.askstring **kwargs ifcancel=""

    if not new_filename.strip(): return filename # empty string

    invalid_chars = ["\\", "/", "*", "?", '"', "<", ">", "|"]
    for char in invalid_chars: # check for chars that cannot be used
        if char in new_filename: 
            showwarning(title="invalid filename", message=f"filename cannot contain: \n{' '.join(invalid_chars)}") 
            return filename # break loop
    else:
        # save before to avoid windows filenotfound
        rewrite_file(f"{notes_root}{filename}.txt", content)
        replace(f"{notes_root}{filename}.txt", f"{notes_root}{new_filename}.txt")
        return new_filename