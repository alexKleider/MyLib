#!/usr/bin/env python3

# File: MyLib/pipe_fastener.py

"""
Given the OD of a pipe, distance between bends is provided.
"""

from math import pi

print(f""" Decimal equivalents...
    1/16 : {(1/16):.5f}
    1/8  : {(1/8):.5f}
    3/16 : {(3/16):.5f}
    1/4  : {(1/4):.5f}
    5/16 : {(5/16):.5f}
    3/8  : {(3/8):.5f}
    7/16 : {(7/16):.5f}
    1/2  : {(1/2):.5f}
    9/16 : {(9/16):.5f}
    5/8  : {(5/8):.5f}
    11/16: {(11/16):.5f}
    3/4  : {(3/4):.5f}
    13/16: {(13/16):.5f}
    7/8  : {(7/8):.5f}
    15/16: {(15/16):.5f}
""")

#print(f" pi = {pi:.5f}")

od = float(input("Provide outer diameter in deximal inches: "))

circum = pi * od
u_len = 1/2 * circum + 2 * od/2

print(f"Make bends {u_len:.3f} apart.")
