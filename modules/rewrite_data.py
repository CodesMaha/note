from platform import system
from datetime import datetime

def label_w_date() -> str:
    """return date. e.g. 9-mar-2026-2144"""
    if system() == "Windows":
        date = datetime.now().strftime("%#d-%#b-%Y-%H%M").lower()
    else:
        date = datetime.now().strftime("%-d-%-b-%Y-%H%M").lower()
    return date

def rewrite_file(filename, data: list[str]) -> None:
    '''rewrite existing file else create new one'''
    with open(filename, "w") as f:
        f.write("\n".join(data))