#!/usr/bin/env python3

import sys

if len(sys.argv) > 1:
    with open(sys.argv[1]) as f:
        data = f.read()
else:
    data = sys.stdin.read()

data = data.strip()  

graph = {}
colors = ['r', 'o', 'y', 'g', 'b', 'v']
colorsLen = len(colors)

for i1, c1 in enumerate(colors):
    for i2, c2 in enumerate(colors):
        if c1 == c2 or (c1, c2) in graph:
            continue
        step = i2 - i1
        graph[(c1, c2)] =  step
        graph[(c2, c1)] = colorsLen - step 

pathLen = 0 

# pos = 'r'
# for nextPos in data:
#     step = len(colors) if pos == nextPos else graph[(pos, nextPos)]
#     pathLen += step
#     print((pos, nextPos), step, pathLen)
#     pos = nextPos

# print(pathLen)

counts = {}
for c in data:
    counts[c] = counts.get(c, 0) + 1

for c in colors:
    pairs = sorted(
        ((k, v) for k, v in graph.items() if k[0] == c),
        key=lambda kv: kv[1],
        reverse=True,
    )
    # print(pairs[0]) 







