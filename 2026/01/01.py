#!/usr/bin/env python3

import sys

def multiply_keys(keys):
    result = 1
    for k in keys:
        result *= k
    return result


if len(sys.argv) > 1:
    with open(sys.argv[1]) as f:
        data = f.read()
else:
    data = sys.stdin.read()

numbers = [int(x) for x in data.split()]
counts = {n: 0 for n in numbers}
for n in numbers: counts[n] += 1

counts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True))
top3 = list(counts.keys())[:3]
lowest3 = list(counts.keys())[-3:][::-1]


print("Most common:", multiply_keys(top3))
print("Least common:", multiply_keys(lowest3))