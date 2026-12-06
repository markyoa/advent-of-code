
from collections import deque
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

def find_middle_vertex(vertices, degree_vertices):
    a = int(len(vertices) ** 0.5)

    logger.debug("========== FIND MIDDLE VERTEX ==========")
    logger.debug("Total vertices: %s", len(vertices))
    logger.debug("Grid dimensions: %s x %s", a, a)

    corners = degree_vertices[2]

    logger.debug("Found corners: %s", corners)

    # BFS from each corner
    corner_distances = []

    for corner in corners:
        logger.debug("----------------------------------------")
        logger.debug("Starting BFS from corner: %s", corner)

        distances = bfs(vertices, corner)

        logger.debug("BFS completed from corner: %s", corner)
        logger.debug("Visited vertices: %s", len(distances))
        logger.debug("Maximum distance: %s", max(distances.values()))

        corner_distances.append(distances)

        # Log distances for every vertex
        for vertex, distance in sorted(distances.items()):
            logger.debug(
                "Corner %s -> vertex %s: distance %s",
                corner,
                vertex,
                distance
            )

    # Calculate maximum distance from any corner
    logger.debug("========== CALCULATING ECCENTRICITIES ==========")

    eccentricities = {}

    for vertex in vertices:
        distances = [
            corner_distance[vertex]
            for corner_distance in corner_distances
        ]

        eccentricity = max(distances)
        eccentricities[vertex] = eccentricity

        logger.debug(
            "Vertex %s -> corner distances %s -> eccentricity %s",
            vertex,
            distances,
            eccentricity
        )

    # Find minimum eccentricity
    minimum_eccentricity = min(eccentricities.values())

    logger.debug("========== FINDING CENTRE ==========")
    logger.debug("Minimum eccentricity: %s", minimum_eccentricity)

    middle_vertices = {
        vertex
        for vertex, eccentricity in eccentricities.items()
        if eccentricity == minimum_eccentricity
    }

    logger.debug("Middle vertices: %s", middle_vertices)
    logger.debug("========================================")

    return middle_vertices

data = read_input()
vertices, degree_vertices = parse_adjacency(data)

middle = find_middle_vertex(vertices, degree_vertices)

logger.info("Final middle vertex: %s", middle)
