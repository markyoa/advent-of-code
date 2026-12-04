#!/usr/bin/env python3

from utils import read_input

data = read_input()

#   - every tree/grass is its own coordinate (x, y, t)
#   - a square is 4 trees that fall into the square rule:
#   - iterate coordinates, calculate all possible step squares with the current
#     coordinate as top; max step (get dimensions -> max graph step) is current max(0 , min (max -x , max -y))
#
#   - same as no rotation squares only check is rotated when coordinate is top
#   - angles need to be tried for offbounds - depends on top coordinate
#   - possible rotations = step 
#
# Construct graph
#   - parse input into 2d array by \n
#   - x and y are indexes, t is the value of a square: 1 is tree, 0 is grass
#   - len d1, len d2 is max x, max y
def build_graph(data):
    return [[1 if c == '#' else 0 for c in line] for line in data.splitlines()]

# 1 is tree, 0 is grass out of bounds is not a tree (assumes square grid)
def is_tree(graph, graph_height, x, y):
    return 0 <= y < graph_height and 0 <= x < graph_height and graph[y][x] == 1

# Min in bounds step
def get_max_step_offset(graph_height, x, y):
    xStep = graph_height - x - 1
    yStep = graph_height - y - 1

    return max(0, min(xStep, yStep))

# Square rule / is square:
#         (x,        y)
#         (x + step, y)
#         (x,        y + step)
#         (x + step, y + step)
def is_square(graph, graph_height, x, y, step):
    return (
        is_tree(graph, graph_height, x, y)
        and is_tree(graph, graph_height, x + step, y)
        and is_tree(graph, graph_height, x, y + step)
        and is_tree(graph, graph_height, x + step, y + step)
    )

# Rotated square rule / is rotated square (rotation r = 1 … step-1):
#         (x,                y)
#         (x + step - r,     y + r)
#         (x - r,            y + step - r)
#         (x + step - 2*r,   y + step)
def is_rotated_square(graph, graph_height, x, y, step, r):
    return (
        is_tree(graph, graph_height, x, y)
        and is_tree(graph, graph_height, x + step - r, y + r)
        and is_tree(graph, graph_height, x - r, y + step - r)
        and is_tree(graph, graph_height, x + step - 2*r, y + step)
    )

# Return [1... rotations] for found rotated squares zero for not found
def find_rotated_squares(graph, graph_height, x, y, step):
    rotated_squares = 0

    for r in range(1, step):
        rotated_squares += 1 if is_rotated_square(graph, graph_height, x, y, step, r) else 0

    return rotated_squares

# Return 1 for found and zero for not found
def find_square(graph, graph_height, x, y, step):
    return 1 if is_square(graph, graph_height, x, y, step) else 0

# Find squares
#   - iterate 2d array and for each coordinate:
#       - calculate max step
#       - for each step, check for square or not and add to total squares
def find_all_squares(graph):
    squares = 0
    rotated_squared = 0
    graph_height = len(graph) # assume its a square    

    for y in range(graph_height):
        for x in range(graph_height):
            max_cell_step = get_max_step_offset(graph_height, x, y)

            # One suqare per size
            for step in range(1, max_cell_step + 1):
                squares += find_square(graph, graph_height, x, y, step)

            # Rotated square can be larger than non rotated max step
            # r = 1 … step-1: r=0 and r=step are straight squares, already counted by find_square
            for step in range(1, graph_height - y):
                rotated_squared += find_rotated_squares(graph, graph_height, x, y, step)

    return (squares, rotated_squared)

graph = build_graph(data)
squares =  find_all_squares(graph)

print("No rotation Squares: ", squares[0])
print("All squares: ", squares[0] + squares[1])

