from pathlib import Path
import os

with open(Path("files/demo.txt"), 'r') as fp:
    print(fp.read())

print(Path.cwd())
os.chdir(Path.home()) #change the working directory
print(Path.cwd())




