"""Exact finite check of the spectral inequality for labeled graphs of order 2–5."""

from fractions import Fraction
from itertools import combinations
from math import isqrt

SCALE = 10**6


def inertia(matrix, scale=1, shift=0):
    """Return the positive, negative, and zero indices of scale*matrix-shift*I."""
    form = [[Fraction(scale * value - (shift if row == col else 0))
             for col, value in enumerate(entries)] for row, entries in enumerate(matrix)]
    positive = negative = 0
    while form:
        size = len(form)
        pivot = next((idx for idx in range(size) if form[idx][idx]), None)
        if pivot is not None:
            diagonal = form[pivot][pivot]
            positive += diagonal > 0
            negative += diagonal < 0
            rest = [idx for idx in range(size) if idx != pivot]
            form = [[form[row][col] - form[row][pivot] * form[pivot][col] / diagonal
                     for col in rest] for row in rest]
            continue
        pair = next(((row, col) for row, col in combinations(range(size), 2)
                     if form[row][col]), None)
        if pair is None:
            return positive, negative, size
        first, second = pair
        bridge = form[first][second]
        positive += 1
        negative += 1
        rest = [idx for idx in range(size) if idx not in pair]
        form = [[form[row][col] - (form[row][first] * form[second][col]
                                  + form[row][second] * form[first][col]) / bridge
                 for col in rest] for row in rest]
    return positive, negative, 0


def multiply(left, right):
    return [[sum(lhs * rhs for lhs, rhs in zip(row, col)) for col in zip(*right)] for row in left]


def connected(adjacency):
    seen = {0}
    pending = [0]
    while pending:
        for neighbor, present in enumerate(adjacency[pending.pop()]):
            if present and neighbor not in seen:
                seen.add(neighbor)
                pending.append(neighbor)
    return len(seen) == len(adjacency)


def check_order(order):
    possible = list(combinations(range(order), 2))
    totals = [0, 0, 0, 0]
    for mask in range(1 << len(possible)):
        adjacency = [[0] * order for _ in range(order)]
        edges = [edge for bit, edge in enumerate(possible) if mask >> bit & 1]
        for first, second in edges:
            adjacency[first][second] = adjacency[second][first] = 1
        if not connected(adjacency):
            continue
        totals[0] += 1
        degrees = list(map(sum, adjacency))
        laplacian = [[degrees[row] if row == col else -adjacency[row][col]
                      for col in range(order)] for row in range(order)]
        if sorted(degrees) == [1] * (order - 1) + [order - 1]:
            scaled_adjacency = [[(order - 1) * entry for entry in row] for row in adjacency]
            if multiply(multiply(adjacency, adjacency), adjacency) != scaled_adjacency:
                raise ValueError((order, mask, 'adjacency cubic'))
            if inertia(adjacency) != (1, 1, order - 2):
                raise ValueError((order, mask, 'adjacency inertia'))
            expected = (1, 0, 1) if order == 2 else (1, 1, order - 2)
            shifted = 0 if order == 2 else 1
            if inertia(laplacian, shift=shifted) != expected:
                raise ValueError((order, mask, 'Laplacian equality'))
            if len(edges) != order - 1 or any(degrees[first] * degrees[second] != order - 1
                                              for first, second in edges):
                raise ValueError((order, mask, 'Randic equality'))
            totals[1] += 1
        elif len(edges) == len(possible):
            if inertia(adjacency, shift=order - 1) != (0, order - 1, 1):
                raise ValueError((order, mask, 'clique adjacency'))
            if inertia(laplacian, shift=order) != (0, 1, order - 1):
                raise ValueError((order, mask, 'clique Laplacian'))
            if 2 * sum(Fraction(1, degrees[i]) for i, j in edges) != order:
                raise ValueError((order, mask, 'clique Randic'))
            totals[2] += 1
        else:
            lower, upper = 0, SCALE * (order - 1)
            while lower < upper:
                mid = (lower + upper) // 2
                if inertia(adjacency, SCALE, mid)[0] > 0:
                    lower = mid + 1
                else:
                    upper = mid
            randic_lower = sum(isqrt(SCALE**2 // (degrees[first] * degrees[second]))
                               for first, second in edges)
            d = sorted(degrees)[-2]
            if 2 * (lower - randic_lower) >= SCALE * (d - 1):
                raise ValueError((order, mask, 'strict degree bound'))
            if inertia(laplacian, shift=d)[1] > order - 2:
                raise ValueError((order, mask, 'second Laplacian eigenvalue'))
            totals[3] += 1
    return totals


if __name__ == '__main__':
    print('Order | Connected labeled graphs | Stars (including K2) | Other cliques | Remaining')
    for size in range(2, 6):
        print(size, *check_order(size), sep=' | ')
