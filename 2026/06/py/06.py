
from collections import deque
from math import sqrt

from utils import read_input, setup_logger


logger = setup_logger(__name__, __file__)


def parse_instruction(line):
    neighbours = []

    vertex_str, neighbours_str = line.split("-", 1)
    vertex = int(vertex_str.strip())

    for neighbour_str in neighbours_str.split(","):
        neighbours.append(int(neighbour_str.strip()))

    return vertex, neighbours


def update_degree(degree_vertices, vertex, degree_curr, degree_prev):
    degree_vertices.setdefault(degree_prev, set()).discard(vertex)
    degree_vertices.setdefault(degree_curr, set()).add(vertex)


def update_vertex(vertices, degree_vertices, vertex, neighbours):
    neighbours_total = vertices.setdefault(vertex, set())

    degree_prev = len(neighbours_total)
    neighbours_total.update(neighbours)
    degree_curr = len(neighbours_total)

    update_degree(degree_vertices, vertex, degree_curr, degree_prev)

    for neighbour in neighbours:
        neighbour_total = vertices.setdefault(neighbour, set())

        neighbour_prev = len(neighbour_total)
        neighbour_total.add(vertex)
        neighbour_curr = len(neighbour_total)

        update_degree(
            degree_vertices, neighbour, neighbour_curr, neighbour_prev
        )


def parse_adjacency(data):
    vertices = {}
    degree_vertices = {}

    for line in data.splitlines():
        if not line.strip():
            continue

        vertex, neighbours = parse_instruction(line)
        update_vertex(vertices, degree_vertices, vertex, neighbours)

    return vertices, degree_vertices


def bfs(vertices, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        vertex = queue.popleft()

        for neighbour in vertices[vertex]:
            if neighbour not in distances:
                distances[neighbour] = distances[vertex] + 1
                queue.append(neighbour)

    return distances


def find_middle(vertices, degree_vertices):
    a = int(sqrt(len(vertices)))

    middle_distance = a - 1
    corners = degree_vertices.get(2, set())

    corner_distances = {}

    for corner in corners:
        logger.debug("Calculating distances from corner %s", corner)
        corner_distances[corner] = bfs(vertices, corner)

    for inner_vertex in degree_vertices.get(4, set()):
        is_middle = True

        for corner in corners:
            corner_distance = corner_distances[corner][inner_vertex]

            if corner_distance != middle_distance:
                is_middle = False
                break

        if is_middle:
            logger.info("Found middle vertex: %s", inner_vertex)
            return inner_vertex

    return None


def manhattan_distance(coordinates_a, coordinates_b):
    return (
        abs(coordinates_a[0] - coordinates_b[0])
        + abs(coordinates_a[1] - coordinates_b[1])
    )


def find_coordinate_candidates(coordinates, target_distances):
    candidates = None

    for vertex, (x, y) in coordinates.items():
        distance = target_distances[vertex]

        current = {
            (cx, cy)
            for cx in range(x - distance, x + distance + 1)
            for cy in range(y - distance, y + distance + 1)
            if manhattan_distance((x, y), (cx, cy)) == distance
        }

        if candidates is None:
            candidates = current
        else:
            candidates &= current

    return candidates or set()



def validate_target_candidates(
    vertices,
    known_coordinates,
    degree_vertices,
    target
):
    # Calculate initial target candidates.
    target_distances = {
        vertex: bfs(vertices, vertex)[target]
        for vertex in known_coordinates
    }

    candidates = find_coordinate_candidates(
        known_coordinates,
        target_distances
    )

    logger.info(
        "Initial candidates for %s: %s",
        target,
        candidates
    )

    # Use only the four corners.
    corners = degree_vertices.get(2, set())

    # Calculate graph distances from target to corners.
    target_graph_distances = bfs(vertices, target)

    # Calculate graph distances from corners to known vertices.
    corner_distances = {
        corner: bfs(vertices, corner)
        for corner in corners
    }

    # Generate possible coordinates for each corner.
    corner_candidates = {}

    for corner in corners:
        distances = {
            known: corner_distances[corner][known]
            for known in known_coordinates
        }

        corner_candidates[corner] = find_coordinate_candidates(
            known_coordinates,
            distances
        )

    # Filter target candidates using corner distances.
    for corner in corners:
        graph_distance = target_graph_distances[corner]

        candidates = {
            candidate
            for candidate in candidates
            if any(
                manhattan_distance(candidate, corner_position)
                == graph_distance
                for corner_position in corner_candidates[corner]
            )
        }

        logger.debug(
            "Corner %s: remaining target candidates %s",
            corner,
            candidates
        )

    logger.info(
        "Final candidates for %s: %s",
        target,
        candidates
    )

    return candidates


# Known physical coordinates.
known_coordinates = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

data = read_input()

vertices, degree_vertices = parse_adjacency(data)

middle = find_middle(vertices, degree_vertices)

target = 2026

candidates = validate_target_candidates(
    vertices,
    known_coordinates,
    degree_vertices,
    target
)

logger.info("Final result: %s", candidates)