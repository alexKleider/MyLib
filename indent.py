#!/usr/bin/env python3

# File: new_indent.py

"""
Accepts a text file and indents each line (to a
default of 6 spaces or as specified by the -i option.)
First positional parameter must be a file name.
The name of the output file may be specified using 
the -o, --outfile option
"""

import os
import sys
import argparse

d_indent = 6
d_outfile = "indented.txt"

parser = argparse.ArgumentParser()
parser.add_argument("infile",
        help="Must specify input file!")
parser.add_argument("-i", "--indent",
        help=f"indentation: default is {d_indent}",
        type=int,
        default=d_indent)
parser.add_argument("-o", "--outfile",
        help=f"""output file: default is {d_outfile}""",
        default=d_outfile)
parser.add_argument("-v", "--verbose",
        help="increase output verbosity",
        action="store_true")
args = parser.parse_args()

if args.verbose:
    print("Running new_indent.py")
    for k, v in vars(args).items():
        print(f"{k} set to {v}")

with open(args.infile, 'r') as source:
    text = source.read()
with open(args.outfile, 'w') as dest:
    for line in text.split('\n'):
        dest.write(' '*args.indent + line + '\n')
print(f"Indented data sent to {dest.name}.")

if __name__ == "__main__":
    pass
