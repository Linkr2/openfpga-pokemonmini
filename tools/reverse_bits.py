#!/usr/bin/env python3
"""Convert a Quartus .rbf bitstream into the bit-reversed .rev file the Analogue Pocket loads."""
import sys

if len(sys.argv) != 3:
    sys.exit("usage: reverse_bits.py <input.rbf> <output.rev>")

# Lookup table mapping every byte to itself with the bit order reversed
table = bytes(int(f"{value:08b}"[::-1], 2) for value in range(256))

with open(sys.argv[1], "rb") as source:
    data = source.read()

with open(sys.argv[2], "wb") as output:
    output.write(data.translate(table))
