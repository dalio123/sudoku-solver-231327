# Fastest 64-Grid Sudoku Solver in Python

Entry for [make.fun bounty u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909](https://make.fun/bounty/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909).

[![make.fun · u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909](https://make.fun/badge/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909.svg)](https://make.fun/bounty/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909)
[![rank](https://make.fun/badge/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909/dalio123/sudoku-solver-231327/rank.svg)](https://make.fun/bounty/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909)
[![reward](https://make.fun/badge/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909/dalio123/sudoku-solver-231327/reward.svg)](https://make.fun/bounty/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909)

## Solver

Bitmask-based backtracking with MRV (Minimum Remaining Values) heuristic and forward checking. Uses Python 3.13 standard library only.

- Precomputed peer lists for each cell
- Bitmask representation for candidate digits (1-9)
- Forward checking on assignment
- MRV variable ordering for search

## Usage

```bash
python3.13 main.py < input.in > output.out
```

Input format: first line T (number of puzzles, ≤64), then T puzzles of 9 lines each with 9 digits (0 for blanks).

Output format: 9 lines of 9 digits per puzzle, no blank lines between puzzles.