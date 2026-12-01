#!/usr/bin/env python3

import sys

if len(sys.argv) > 1:
    # Read from file
    with open(sys.argv[1]) as f:
        data = f.read()
else:
    data = sys.stdin.read()

numbers = [int(x) for x in data.split()]
counts = {n: 0 for n in numbers}
for n in numbers: counts[n] += 1

counts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True))

for k, v in list(counts.items())[:3]: print(k)




