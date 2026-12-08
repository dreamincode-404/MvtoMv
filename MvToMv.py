import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

#user input for source dir and destination directory
#user_src = input(r" ")
#user_dir = input(r" ")

#User dialog filepicker mode
root = tk.Tk()
root.withdraw()

#catch Windows errors if they show
try:
    user_src = filedialog.askdirectory(
    title = "Go to source folder"
    )
    user_dir = filedialog.askdirectory(
        title="Locate new home UwU"
    )
    # lazy to implement progress bar so deal with it
    #tk.messagebox.Message(
    #    message="Moving your stuff now... CHOP CHOP"
    #)

    # file movement paths
    src, dest = Path(user_src), Path(user_dir)

    for item in src.rglob('*'):
        if item.is_file():
            shutil.copy2(item, dest / item.name)

except WindowsError:
    tk.messagebox.showerror(
        message = "Mhm wut u do?? how about we try again yeh?"
    )
