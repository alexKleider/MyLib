#!/usr/bin/env python3

# File: end_limit.py

"""
Requires a file name parameter
+/- a letter count integer as a second param.
Returns a file with consisting of the end of contents of the file
limited to the maximum number of lines which keep the file length
within letter_count (which defaults to 250.)
"""

import sys

#print(f"{len(__doc__)=}")

#print(f"{__doc__}")
#print(__doc__[-125:])

def tail(text, n):
    """returns the last n characters in text"""
    res = text[-n:]
#   print(res)
    n = res.find("\n")
    ret = res[n+1:]
#   print(ret)
    return ret

print(tail(__doc__, 90))

sys.exit()

message ="<end_limit.py> is still a work in progress." 
print(message)

infile = "/home/alex/Git/BP/bps.txt"  # default BP file

n_param = len(sys.argv)
print(f"{n_param=}") 
print(f"{sys.argv[1:]=}")

source = __doc__
print(source)
print(f"{len(source)=}")

ignore = '''
with (infile, 'r') as inf:
    source = infile.read()
    '''


