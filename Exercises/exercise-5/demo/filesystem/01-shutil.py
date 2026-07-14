import shutil
from pathlib import Path

open("new_file.txt", 'w') # this simply create a new empty file in the working directory
shutil.copy(Path.cwd()/"new_file.txt", Path.cwd()/"files")