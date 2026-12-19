#!/usr/bin/env python3
"""Fast 64-grid Sudoku solver using bitmask constraint propagation,
forward checking, and MRV (Minimum Remaining Values) backtracking.

Reads grids from /input/<id>.in, writes solved grids to /output/<id>.out.
"""

import sys
import os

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
    # Use absolute paths as expected by the grader
    input_dir = '/input'
    output_dir = '/output'
    
    # Debug: print what we see
    print(f"input_dir exists: {os.path.exists(input_dir)}", file=sys.stderr)
    print(f"output_dir exists: {os.path.exists(output_dir)}", file=sys.stderr)
    
    # Find the input file
    try:
        input_files = os.listdir(input_dir)
        print(f"input_files: {input_files}", file=sys.stderr)
    except FileNotFoundError as e:
        print(f"input_dir not found: {e}", file=sys.stderr)
        return
    
    if not input_files:
        print("no input files", file=sys.stderr)
        return
    
    # Process the single input file for this test case
    input_file = os.path.join(input_dir, input_files[0])
    output_file = os.path.join(output_dir, input_files[0].replace('.in', '.out'))
    
    print(f"input_file: {input_file}", file=sys.stderr)
    print(f"output_file: {output_file}", file=sys.stderr)
    
    # Read all lines from input file
    with open(input_file, 'r') as f:
        lines = f.read().strip().splitlines()
    
    print(f"read {len(lines)} lines", file=sys.stderr)
    
    if not lines:
        return
    
    # First line is T (number of puzzles)
    try:
        t = int(lines[0].strip())
        print(f"T = {t}", file=sys.stderr)
    except ValueError:
        print("failed to parse T", file=sys.stderr)
        return
    
    # Process each puzzle (9 lines each)
    results = []
    idx = 1
    for _ in range(min(t, 64)):
        if idx + 9 <= len(lines):
            grid = ''.join(lines[idx:idx+9])
            idx += 9
            solved = solve_line(grid)
            # Output as 9 lines of 9 digits
            for i in range(0, 81, 9):
                results.append(solved[i:i+9])
    
    print(f"writing {len(results)} result lines", file=sys.stderr)
    
    # Write results
    with open(output_file, 'w') as f:
        f.write('\n'.join(results) + '\n')
    
    print("done writing", file=sys.stderr)


if __name__ == '__main__':
    main()