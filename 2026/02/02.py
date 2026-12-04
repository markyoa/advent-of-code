#!/usr/bin/env python3

import sys

if len(sys.argv) > 1:
    with open(sys.argv[1]) as f:
        data = f.read()
else:
    data = sys.stdin.read()


data = data.strip()  

def build_graph(colors, maxStep):
    graph = {}
    for i1, c1 in enumerate(colors):
        for i2, c2 in enumerate(colors):
            if c1 == c2 or (c1, c2) in graph:
                continue
            step = i2 - i1
            graph[(c1, c2)] = step
            graph[(c2, c1)] = maxStep - step
    return graph


def count_graph(data):
    graphCounts = {}
    for c in data:
        graphCounts[c] = graphCounts.get(c, 0) + 1
    return graphCounts


def build_sorted_graph(graph):
    sortedGraph = {}
    for c in dict.fromkeys(k[0] for k in graph):
        pairs = sorted(
            ((k[1], v) for k, v in graph.items() if k[0] == c),
            key=lambda kv: kv[1],
            reverse=True,
        )
        sortedGraph[c] = dict(pairs)
    return sortedGraph


def get_furthest_color(c, indices, sorted_graph):
    for k in sorted_graph[c]:
        if k in indices:
            continue
        return k
    return None


colors = ['r', 'o', 'y', 'g', 'b', 'v']
maxStep = len(colors)
graph = build_graph(colors, maxStep)

pathLen = 0

# Part 1
pos = 'r'
for nextPos in data:
    step = maxStep if pos == nextPos else graph[(pos, nextPos)]
    pathLen += step
    pos = nextPos

print("Path lenght: ", pathLen)

# Part 2
graphCounts = count_graph(data)
sortedGraph = build_sorted_graph(graph)

pos = 'r'
addedColors = {pos} | {c for c in colors if graphCounts.get(c, 0) == 0}
pathLen = maxStep * graphCounts.get(pos, 0)

while True:
    cFurtest = get_furthest_color(pos, addedColors, sortedGraph)

    if cFurtest == None:
        break

    step = graph[(pos, cFurtest)]
    pos = cFurtest
    addedColors.add(pos)
    count = graphCounts[pos]
    add = step + (count - 1) * maxStep
    pathLen += add

print("Path max length: ", pathLen)
