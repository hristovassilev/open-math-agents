"""Check the finite certificates for A300001 using only the Python standard library."""

from collections import Counter, defaultdict
from itertools import combinations, product
from typing import NamedTuple


class Tile(NamedTuple):
    direction: str
    i: int
    j: int
    size: int


def vertices(tile):
    direction, i, j, size = tile
    corner = (i, j) if direction == "U" else (i + size, j + size)
    return (corner, (i + size, j), (i, j + size))


def cells(tile):
    """The up and down unit cells whose interiors lie in the tile."""
    direction, i, j, size = tile
    for x in range(size):
        for y in range(size):
            if direction == "U":
                if x + y < size:
                    yield Tile("U", i + x, j + y, 1)
                if x + y < size - 1:
                    yield Tile("D", i + x, j + y, 1)
            else:
                if x + y >= size:
                    yield Tile("U", i + x, j + y, 1)
                if x + y >= size - 1:
                    yield Tile("D", i + x, j + y, 1)


def placements(side, size):
    for i in range(side):
        for j in range(side):
            if i + j + size <= side:
                yield Tile("U", i, j, size)
            if i + j + 2 * size <= side:
                yield Tile("D", i, j, size)


def finish(side, large):
    """Fill disjoint prescribed tiles with units; return None on overlap or escape."""
    remaining = set(cells(Tile("U", 0, 0, side)))
    for tile in large:
        inside = set(cells(tile))
        assert len(inside) == tile.size ** 2
        if not inside <= remaining:
            return None
        remaining.difference_update(inside)
    return tuple(large) + tuple(sorted(remaining))


def separation_tests(tiles):
    """Return the no-six-corners and the contiguous-segments tests separately."""
    incidence = Counter()
    intervals = defaultdict(list)
    for tile in tiles:
        points = vertices(tile)
        incidence.update(points)
        for (x, y), (xx, yy) in zip(points, points[1:] + points[:1]):
            if x == xx:
                line, ends = ("x", x), (y, yy)
            elif y == yy:
                line, ends = ("y", y), (x, xx)
            else:
                assert x + y == xx + yy
                line, ends = ("sum", x + y), (x, xx)
            intervals[line].append(tuple(sorted(ends)))
    contiguous = True
    for pieces in intervals.values():
        pieces.sort()
        right = pieces[0][0]
        for left, end in pieces:
            if left > right:
                contiguous = False
            right = max(right, end)
    return max(incidence.values()) < 6, contiguous


# The entries are the nonunit tiles in the paper, ordered by tile count n=13..28.
U = lambda i, j, s: Tile("U", i, j, s)
D = lambda i, j, s: Tile("D", i, j, s)
witnesses = [
    (4, [U(0, 0, 2)]),
    (5, [U(0, 0, 3), U(0, 3, 2)]),
    (6, [U(0, 0, 4), U(0, 4, 2), D(0, 2, 2)]),
    (4, []),
    (5, [U(0, 0, 3)]),
    (6, [U(0, 0, 4), U(0, 4, 2)]),
    (5, [U(0, 0, 2), U(0, 2, 2)]),
    (6, [U(0, 0, 3), U(0, 3, 3)]),
    (6, [U(0, 0, 4)]),
    (5, [U(0, 0, 2)]),
    (7, [U(0, 0, 4), U(0, 4, 3), D(0, 2, 2)]),
    (6, [U(0, 0, 2), U(0, 2, 2), U(0, 4, 2), D(0, 0, 2)]),
    (5, []),
    (7, [U(0, 0, 4), U(0, 4, 3)]),
    (6, [U(0, 0, 2), U(0, 2, 2), U(0, 4, 2)]),
    (6, [U(0, 0, 3)]),
]


def check_witnesses():
    for n, (side, large) in enumerate(witnesses, start=13):
        tiles = finish(side, large)
        assert tiles is not None and len(tiles) == n
        assert n == 15 or 3 * side < n + 2
    for side in (2, 3, 4):
        tiles = finish(side, [U(0, 1, side - 1)])
        assert len(tiles) == 2 * side
        assert U(0, 0, 1) in tiles
        assert all(separation_tests(tiles))


def exceptional_by_sizes():
    """Enumerate all seven-pair or four-plus-two-pair side multisets."""
    small = list(placements(6, 2))
    large = list(placements(6, 4))
    families = [combinations(small, 7),
                ((big,) + pair for big, pair in product(large, combinations(small, 2)))]
    enumerated = set()
    for choices, expected in zip(families, ((57, 15, 0), (57, 12, 0))):
        total = no_six = separated = 0
        for prescribed in choices:
            tiles = finish(6, prescribed)
            if tiles is None:
                continue
            assert len(tiles) == 15
            total += 1
            no_six_corners, contiguous = separation_tests(tiles)
            no_six += no_six_corners
            separated += no_six_corners and contiguous
            enumerated.add(frozenset(tiles))
        assert (total, no_six, separated) == expected
        print("tilings, without sixfold corner, separated:", total, no_six, separated)
    return enumerated


def exceptional_by_exact_cover():
    """Independent search by first uncovered cell, without prescribing tile sizes."""
    board = frozenset(cells(U(0, 0, 6)))
    through = defaultdict(list)
    for size in range(1, 7):
        for tile in placements(6, size):
            region = frozenset(cells(tile))
            for cell in region:
                through[cell].append((tile, region))

    def search(remaining, chosen):
        if not remaining:
            if len(chosen) == 15:
                yield frozenset(chosen)
            return
        slots = 15 - len(chosen)
        if not 0 < slots <= len(remaining):
            return
        for tile, region in through[min(remaining)]:
            if region <= remaining:
                yield from search(remaining - region, chosen + (tile,))

    return set(search(board, ()))


if __name__ == "__main__":
    check_witnesses()
    by_sizes = exceptional_by_sizes()
    by_cells = exceptional_by_exact_cover()
    assert by_sizes == by_cells and len(by_cells) == 114
    print("All 16 unrestricted witnesses, 3 separated seeds and 114 exceptional tilings verified.")
