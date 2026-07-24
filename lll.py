#!/usr/bin/env python3

# File: lll.py

"""
Limit Line Length
or
Line Length Limiter
"""

from pathlib import Path
import argparse

d_max_len = 70  # DEFAULT maximum line length
d_outfile = "length_limited.txt"  # name of DEFAULT
                                  # output file
parser = argparse.ArgumentParser()
parser.add_argument("infile",
        help="Must specify input file.")
parser.add_argument("-l","--line_length",
    help=f"maximum line length: default is {d_max_len}",
            default=f"{d_max_len}", type=int)
parser.add_argument("-o", "--outfile",
    help=f"""outfile file, defaults to {d_outfile}""",
    default=f"{d_outfile}")
parser.add_argument("-v","--verbose",
                help="increase output verbosity",
                action="store_true")
args = parser.parse_args()

if args.verbose:
    print(f"Running {Path(__file__).name}")
    print(f"Reading {args.infile}")
    for k, v in vars(args).items():
        print(f"{k} set to {v}")

def split_on_space_closest_to_max_len(line, max_len):
    """
    Returns a tuple of two (possibly empty) strings.
    If the line is <= <max_len>: it is returned as t[0] & t[1] is ''.
    If indented beyond <max_len> t[0] is '' & t[1] is line[max_len:]
    If there are no spaces then t[0] is <line> and t[1] is ''.
    If the first space is beyond <max_len>: t[0] is up to the space
    and t[1] what was after the space.
    Otherwise the line is broken at a space such that t[0] is the
    longest it can be up to max_len and t[1] is what comes after the space.
    Trailing spaces are stripped.
    """
    line = line.rstrip()
    line_length = len(line)
    if line_length <= max_len:  # simplest scenario
        return (line, '')       # empty lines included
    original_line = line
    unindented_line = line.lstrip()
    n_leading_spaces = line_length - len(unindented_line)
    if n_leading_spaces > max_len:  # big indentation!!!
        return ('', line[max_len:])
    indentation = unindented_line[:n_leading_spaces]
    max_len -= n_leading_spaces
    i_last_space = unindented_line.rfind(' ')
    if i_last_space == -1:  # no spaces on which to split
        return (line, '')
    i_space = unindented_line.find(' ')
    if i_space > max_len:
        return (indentation + unindented_line[:i_space],
                unindented_line[i_space+1:])
    while True:
        next_space = unindented_line.find(' ', i_space+1)
        if (next_space == -1) or (next_space > max_len):
            break
        i_space =next_space
    return (indentation + unindented_line[:i_space],
            unindented_line[i_space +1:])

def limit_line_length(infile, outfile, max_line_len):
    with open(infile, 'r') as source:
        with open(outfile, 'w') as dest:
            for line in source:
                while line:
                    line2write, line = split_on_space_closest_to_max_len(
                            line, max_line_len)
                    dest.write(line2write + '\n')


if __name__ == "__main__":
    limit_line_length(args.infile, args.outfile, args.line_length)
    pass

