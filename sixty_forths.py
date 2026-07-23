#!/usr/bin/env python3

# File: sixty_forths.py

"""
"""
def f_reduced(numerator, even_number):
    n = numerator
    d = even_number
    while True:
        nn, nnn = divmod(n, 2)
        dd, ddd = divmod(d, 2)
        if nnn or ddd:
            return n, d
        else:
            n = nn
            d = dd

def reduced(denominator):
    listing = []
    for r in range(1,denominator + 1):
        nn, dd = f_reduced(r,denominator)
        listing.append(f"{nn:>3}/{dd:<3}")
    return listing

def file(listing, fname):
    with open(fname, 'w') as outf:
        outf.writelines(f"{item}\n" for item in listing)
    print(f"Listing sent to file '{fname}'")

if __name__ == "__main__":
#   print(f_reduced(4, 64))
    file(reduced(64), "64ths.txt")
#   print("Running sixty_forths.py")
