"""Independently verify the periodic-shift CSV using column carries and graph peeling."""

import csv
from collections import deque
from itertools import combinations_with_replacement, product
from pathlib import Path

import numpy as np


def transitions(width):
    half = width // 2
    differences = np.array(list(combinations_with_replacement(range(10), half))[1:],
                           dtype=np.int8)
    row_type = np.dtype((np.void, half))
    row_keys = differences.view(row_type).ravel()
    edges = {}
    images = {}
    for shift in range(1, 10):
        middle = np.full((len(differences), width % 2), shift, dtype=np.int8)
        columns = np.concatenate((shift - differences[:, ::-1], middle,
                                  shift + differences), axis=1)
        # Columns run from units to most significant. Discard the final carry.
        for j in range(width - 1):
            columns[:, j+1] += columns[:, j] // 10
            columns[:, j] %= 10
        columns[:, -1] %= 10
        columns.sort(axis=1)
        following = np.ascontiguousarray(columns[:, -half:] - columns[:, :half][:, ::-1])
        edge = np.searchsorted(row_keys, following.view(row_type).ravel())
        if not np.array_equal(differences[edge], following):
            raise ArithmeticError("successor outside the non-repdigit quotient")
        edges[shift] = edge
        images[shift] = np.unique(edge)
    return differences, edges, images


def classify(width, word, differences, edges, images):
    # States before the last letter of the first round. The last letter maps
    # each distinct subtraction to a distinct number at the boundary.
    states = images[word[0]]
    for shift in word[1:-1]:
        states = np.unique(edges[shift][states])
    following = states
    for shift in word[-1:] + word[:-1]:
        following = edges[shift][following]
    fixed = np.flatnonzero(following == states)
    if len(fixed) != 1:
        return None
    root = int(fixed[0])
    graph = np.searchsorted(states, following)
    if not np.array_equal(states[graph], following):
        raise ArithmeticError("round image is not closed")
    indegree = np.bincount(graph, minlength=len(graph)).tolist()
    depth = [0] * len(graph)
    queue = deque(i for i, count in enumerate(indegree) if count == 0)
    successors = graph.tolist()
    removed = 0
    while queue:
        i = queue.popleft()
        j = successors[i]
        depth[j] = max(depth[j], depth[i] + 1)
        removed += 1
        indegree[j] -= 1
        if indegree[j] == 0:
            queue.append(j)
    if removed != len(states) - 1:
        return None

    index = states[root]
    phases = []
    modulus = 10**width
    repunit = (modulus - 1) // 9
    for shift in word[-1:] + word:  # boundary first, then all phases in order
        digits = "".join(map(str, differences[index, ::-1])) + "0" * (width - width//2)
        value = (int(digits) - int(digits[::-1]) + shift * repunit) % modulus
        phases.append(str(value).zfill(width))
        index = edges[shift][index]
    if phases[-1] != phases[0]:
        raise ArithmeticError("boundary value fails a full round")
    return phases[0], str(1 + depth[root]), " ".join(phases[1:])


def main():
    catalog = Path(__file__).resolve().parents[1] / "notes/data/multiple-shift-constants.csv"
    with catalog.open() as stream:
        expected = {}
        for row in csv.DictReader(stream):
            key = (int(row["width"]), row["shifts"])
            if key in expected:
                raise ValueError(f"duplicate catalog entry {key}")
            expected[key] = row["round_constant"], row["max_rounds"], row["phase_values"]

    observed = {}
    tested = 0
    for width in range(5, 23):
        differences, edges, images = transitions(width)
        for length in (2, 3):
            for word in product(range(1, 10), repeat=length):
                if len(set(word)) < 2 or any(word[i:] + word[:i] < word for i in range(1, length)):
                    continue
                tested += 1
                result = classify(width, word, differences, edges, images)
                if result is not None:
                    observed[width, "".join(map(str, word))] = result
    if tested != 4968 or observed != expected:
        raise ArithmeticError("catalog disagrees with independent enumeration")
    print(f"PASS. {tested} width/word pairs, {len(observed)} hits. All phases and bounds agree.")


if __name__ == "__main__":
    main()
