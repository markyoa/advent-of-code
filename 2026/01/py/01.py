#!/usr/bin/env python3

from utils import read_input

def multiply_keys(keys):
    result = 1
    for k in keys:
        result *= k
    return result


data = read_input()

numbers = [int(x) for x in data.split()]
counts = {n: 0 for n in numbers}
for n in numbers: counts[n] += 1

counts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True))
top3 = list(counts.keys())[:3]
lowest3 = list(counts.keys())[-3:][::-1]


print("Most common:", multiply_keys(top3))
print("Least common:", multiply_keys(lowest3))