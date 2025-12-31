"""
Utility functions to get vertices and edges from common solids
"""
from math import sqrt

GOLDEN_RATIO = (1 + sqrt(5)) / 2
GOLDEN_RATIO_INVERSE = 2 / (1 + sqrt(5))

# Common used types ( type aliases )
Coord = int | float
CoordEdge = list[Coord]
Point = tuple[Coord, Coord, Coord]
Vertices = list[Point]
Edges = list[tuple[CoordEdge, CoordEdge, CoordEdge]]

def squared_distance(px1, py1, pz1, px2, py2, pz2):
    return (px1 - px2)**2 + (py1 - py2)**2 + (pz1 - pz2)**2

def get_tetrahedron() -> tuple[Vertices, Edges]:
    """
    Tetrahedron - 4 faces
    :return vertices and edges
    """
    # Outside cube
    # -------------

    # Get vertices
    cube_vertices = []

    #  {-1 , 1} ** 3
    for nx in range(-1, 3, 2):
        for ny in range(-1, 3, 2):
            for nz in range(-1, 3, 2):
                cube_vertices.append((nx, ny, nz))

    nb = len(cube_vertices)

    # Get edges
    cube_edges = []

    for n1 in range(nb - 1):
        x1, y1, z1 = cube_vertices[n1]
        for n2 in range(n1 + 1, nb):
            x2, y2, z2 = cube_vertices[n2]
            if abs(x1 - x2) + abs(y1 - y2) + abs(z1 - z2) <= 2:
                cube_edges.append(([x1, x2], [y1, y2], [z1, z2]))

    # Tetrahedron
    # -------------

    tetra_vertices = []
    for n1 in range(nb):
        x1, y1, z1 = cube_vertices[n1]
        nb_pos = (x1 > 0) + (y1 > 0) + (z1 > 0)
        if nb_pos % 2 == 1:  # Filter on only one of the two embedded tetrahedrons
            tetra_vertices.append((x1, y1, z1))

    # Get edges from the cube above
    tetra_edges = []
    nb_tetra = len(tetra_vertices)

    for n1 in range(nb_tetra - 1):
        x1, y1, z1 = tetra_vertices[n1]
        nb_pos = (x1 > 0) + (y1 > 0) + (z1 > 0)
        if nb_pos % 2 == 1:  # Filter on only one of the two embedded tetrahedrons
            for n2 in range(n1 + 1, nb_tetra):
                x2, y2, z2 = tetra_vertices[n2]
                if abs(x1 - x2) + abs(y1 - y2) + abs(z1 - z2) == 4:
                    tetra_edges.append(([x1, x2], [y1, y2], [z1, z2]))

    return tetra_vertices, tetra_edges


def get_cube() -> tuple[Vertices, Edges]:
    """
    Cube - 6 faces
    :return vertices and edges
    """
    # Get vertices
    cube_vertices = []

    #  {-1 , 1} ** 3
    for nx in range(-1, 3, 2):
        for ny in range(-1, 3, 2):
            for nz in range(-1, 3, 2):
                cube_vertices.append((nx, ny, nz))

    nb = len(cube_vertices)

    # Get edges
    cube_edges = []

    for n1 in range(nb - 1):
        x1, y1, z1 = cube_vertices[n1]
        for n2 in range(n1 + 1, nb):
            x2, y2, z2 = cube_vertices[n2]
            if abs(x1 - x2) + abs(y1 - y2) + abs(z1 - z2) <= 2:
                cube_edges.append(([x1, x2], [y1, y2], [z1, z2]))

    return cube_vertices, cube_edges

def get_octahedron() -> tuple[Vertices, Edges]:
    """
    Octahedron - 8 faces
    :return vertices and edges
    """
    # Get vertices
    vertices = []

    # {0, 1, 2} x {-1 , 1}
    for ndim in range(3):
        for nsign in range(-1, 3, 2):
            vertex = [0 if ndim != 0 else nsign, 0 if ndim != 1 else nsign, 0 if ndim != 2 else nsign]
            vertices.append(vertex)

    nb = len(vertices)

    # Get edges
    edges = []

    for n1 in range(nb-1):
        x1, y1, z1 = vertices[n1]
        for n2 in range(n1 + 1, nb):
            x2, y2, z2 = vertices[n2]
            if abs(x1-x2) <= 1 and abs(y1-y2) <= 1 and abs(z1-z2) <= 1:
                edges.append(([x1, x2], [y1, y2], [z1, z2]))

    return vertices, edges


def get_dodecahedron() -> tuple[Vertices, Edges]:
    """
    Dodecahedron - 12 faces
    :return vertices and edges
    """
    # Get vertices
    vertices = []

    # Fist part of vertices ( {-1 , 1} ** 3 )
    for nx in range(-1, 3, 2):
        for ny in range(-1, 3, 2):
            for nz in range(-1, 3, 2):
                vertices.append((nx, ny, nz))

    # Second part of vertices with golden ratio
    positions = [[0, 1, 2], [2, 0, 1], [1, 2, 0]]
    for pos in positions:
        for sign1 in range(-1, 3, 2):
            for sign2 in range(-1, 3, 2):
                vertex = [0, 0, 0]
                vertex[pos[1]] = sign1 * GOLDEN_RATIO
                vertex[pos[2]] = sign2 * GOLDEN_RATIO_INVERSE
                vertices.append(vertex)

    nb = len(vertices)

    # Get edges
    edges = []

    for n1 in range(nb - 1):
        x1, y1, z1 = vertices[n1]
        for n2 in range(n1 + 1, nb):
            x2, y2, z2 = vertices[n2]
            sdist = squared_distance(x1, y1, z1, x2, y2, z2)
            if sdist <= 2:
                edges.append(([x1, x2], [y1, y2], [z1, z2]))

    return vertices, edges


def get_icosahedron() -> tuple[Vertices, Edges]:
    """
    Icosahedron - 20 faces
    :return vertices and edges
    """
    # Get vertices
    vertices = []

    positions = [[0, 1, 2], [2, 0, 1], [1, 2, 0]]
    for pos in positions:
        for sign1 in range(-1, 3, 2):
            for sign2 in range(-1, 3, 2):
                vertex = [0, 0, 0]
                vertex[pos[1]] = sign1
                vertex[pos[2]] = sign2 * GOLDEN_RATIO
                vertices.append(vertex)

    nb = len(vertices)

    # Get edges
    edges = []
    sdistances = []

    for n1 in range(nb-1):
        x1, y1, z1 = vertices[n1]
        for n2 in range(n1 + 1, nb):
            x2, y2, z2 = vertices[n2]
            sdist = squared_distance(x1, y1, z1, x2, y2, z2)
            sdistances.append(sdist)
            if sdist <= 5:
                edges.append(([x1, x2], [y1, y2], [z1, z2]))

    return vertices, edges
