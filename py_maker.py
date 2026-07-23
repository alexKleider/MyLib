#!/usr/bin/env python3

# File: py_maker.py

import os
import sys
from pathlib import Path

args = sys.argv
f_names = args[1:]
if not f_names:
    print("No file name specified; need a parameter.")
    sys.exit()
for f_name in f_names:
    if Path(f_name).is_file():
        yn = input(f"{f_name} exists, over write? (y/n): ")
        if yn and yn[0] in "nN":
            print(f"Leaving {f_name} undisturbed!")
            continue
#   print(f"Creating executable file '{f_name}'")
    with open(f_name, 'w') as f:
        print("#!/usr/bin/env python3", file=f)
        print('', file=f)
        print(f"# File: {f_name}", file=f)
        print('', file=f)
        print('"""', file=f)
        print('"""', file=f)
        print('', file=f)
        print('', file=f)
        print('if __name__ == "__main__":', file=f)
        print(f'    print("Running {f_name}")', file=f)
    os.chmod(f_name, 0o755)
    print(f"Created executable '{f_name}'")

    

