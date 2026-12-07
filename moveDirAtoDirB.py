import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog

#user input for source dir and destination directory
#user_src = input(r" ")
#user_dir = input(r" ")

#User dialog filepicker mode
root = tk.Tk()
root.withdraw()

user_src = filedialog.askdirectory(
    title = "Go to source folder"
)
user_dir = filedialog.askdirectory(
    title = "Locate new home UwU"
)

#file movement paths
src, dest =  Path(user_src), Path(user_dir)

for item in src.rglob('*'):
    if item.is_file():
        shutil.copy2(item, dest / item.name)
