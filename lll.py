#!/usr/bin/env python3

# File: lll.py

"""
Limit Line Length
or
Line Length Limiter
"""

import argparse

d_max_len = 70  # default maximum line length

parser = argparse.ArgumentParser()
parser.add_argument("infile",
        help="Must specify input file.")
parser.add_argument("-i","--line_length",
    help=f"optional maximum line length: default: {d_max_len}")
parser.add_argument("-v","--verbose",
                help="increase output verbosity",
                action="store_true")
parser.add_argument("-o", "--outfile",
    help="""optional: name of outfile\n
    If not provided, ouput => new_{args.infile}""")
args = parser.parse_args()


if __name__ == "__main__":
    print("Running lll.py (limit line length)")
    print("Reading {args.infile}")
    for k, v in vars(args).items():
        print(f"args{k[3:]} set to {v}")
#   print(f"args.oufile set to {args.outfile}")
#   if args.indent:
    if args.outfile:
        print(f"Sending output to {args.outfile}")
    else:
        print(f"Sending output to new_{args.infile}")

