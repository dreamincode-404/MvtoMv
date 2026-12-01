import shutil
from pathlib import Path

src, dest =  Path('src/from dir'), Path('src/dest dir')

for item in src.rglob('*'):
    if item.is_file():
        shutil.copy2(item, dest / item.name)
