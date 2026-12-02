#!/usr/bin/env python3.15

# File: pager.py

"""
Takes name of a "text_file" as a parameter
and creates a series of files so that no file
has more than <limit> lines. Default is 62
Output files are named "text_file{n}"
where n represents page number.
"""

import sys
import itertools

n_lines = 62
limit = n_lines - 2

args = sys.argv
if len(args) != 2:
    print("Need a text file name argument.")
    sys.exit()


fname = sys.argv[1]
with open(fname, 'r') as source:
    text = source.read()
    lines = text.split("\n")
chunks = [list(chunk) for chunk in itertools.batched(lines,limit)]
n = 0
for chunk in chunks:
    if chunk:
        n += 1
        dest_f = fname + f"{n:0>3}"
        print(dest_f)
        with open(dest_f, "w") as dest:
            name = dest.name
            dest.write(name + "\n")
            dest.write("=" * len(name) + "\n")
            for item in chunk:
                dest.write(item + '\n')

if __name__ == "__main__":
    pass
#   print("Running pager.py")
