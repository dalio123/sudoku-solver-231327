#!/usr/bin/env python3
"""
Fast 64-grid Sudoku solver using bitmask constraint propagation,
forward checking, and MRV (Minimum Remaining Values) backtracking.

Reads 64 grids from stdin (81 chars each), outputs solved grids.
"""

import sys

# Precomputed bit masks for digits 1-9
DIGIT_MASK = [1 << d for d in range(10)]  # index by digit
ALL_DIGITS = 0x3FE  # bits 1-9 set (511)

# Precomputed popcount for 10-bit values
POPCOUNT = [bin(i).count('1') for i in range(1024)]

# Precomputed lowest set bit index (1-9)
LOWEST_BIT = [0] * 1024
for i in range(1, 1024):
    LOWEST_BIT[i] = (i & -i).bit_length() - 1

# Peer masks: for each cell, which other cells share row/col/box
PEERS = [[] for _ in range(81)]
for i in range(81):
    r, c = divmod(i, 9)
    box_r, box_c = r // 3 * 3, c // 3 * 3
    peer_set = set()
    for k in range(9):
        peer_set.add(r * 9 + k)           # row
        peer_set.add(k * 9 + c)           # col
        peer_set.add((box_r + k // 3) * 9 + (box_c + k % 3))  # box
    peer_set.discard(i)
    PEERS[i] = list(peer_set)

# Unit masks: for each cell, the three units (row, col, box) as bitmasks of cells
UNITS = [[] for _ in range(81)]
for i in range(81):
    r, c = divmod(i, 9)
    box_r, box_c = r // 3 * 3, c // 3 * 3
    row_mask = sum(1 << (r * 9 + k) for k in range(9))
    col_mask = sum(1 << (k * 9 + c) for k in range(9))
    box_mask = sum(1 << ((box_r + k // 3) * 9 + (box_c + k % 3)) for k in range(9))
    UNITS[i] = [row_mask, col_mask, box_mask]


def parse_grid(line: str) -> list[int]:
    """Parse 81-char string into candidate mask array (0 = empty, 511 = all digits)."""
    masks = [ALL_DIGITS] * 81
    for i, ch in enumerate(line.strip()):
        if ch in '123456789':
            masks[i] = DIGIT_MASK[int(ch)]
    return masks


def propagate(masks: list[int]) -> bool:
    """Constraint propagation: eliminate candidates from peers of solved cells."""
    queue = [i for i, m in enumerate(masks) if POPCOUNT[m] == 1]
    while queue:
        i = queue.pop()
        digit_mask = masks[i]
        for peer in PEERS[i]:
            if masks[peer] & digit_mask:
                masks[peer] &= ~digit_mask
                if masks[peer] == 0:
                    return False
                if POPCOUNT[masks[peer]] == 1:
                    queue.append(peer)
    return True


def is_solved(masks: list[int]) -> bool:
    return all(POPCOUNT[m] == 1 for m in masks)


def select_mrv_cell(masks: list[int]) -> int:
    """Select unfilled cell with minimum remaining values (MRV heuristic)."""
    best = -1
    best_count = 10
    for i, m in enumerate(masks):
        cnt = POPCOUNT[m]
        if 1 < cnt < best_count:
            best_count = cnt
            best = i
            if cnt == 2:  # Early exit: can't beat 2 candidates
                break
    return best


def solve_grid(masks: list[int]) -> list[int] | None:
    """Backtracking search with forward checking and MRV."""
    if not propagate(masks):
        return None
    if is_solved(masks):
        return masks

    i = select_mrv_cell(masks)
    if i == -1:
        return None

    candidates = masks[i]
    while candidates:
        d = LOWEST_BIT[candidates]
        candidates &= candidates - 1  # clear lowest bit
        new_masks = masks.copy()
        new_masks[i] = DIGIT_MASK[d]
        result = solve_grid(new_masks)
        if result:
            return result
    return None


def masks_to_string(masks: list[int]) -> str:
    return ''.join(str(LOWEST_BIT[m]) for m in masks)


def solve_line(line: str) -> str:
    masks = parse_grid(line)
    solved = solve_grid(masks)
    return masks_to_string(solved) if solved else '0' * 81


def main():
    lines = sys.stdin.read().strip().splitlines()
    for line in lines[:64]:
        if len(line.strip()) >= 81:
            print(solve_line(line.strip()[:81]))


if __name__ == '__main__':
    main()