# Sudoku Solver

A fast 64-grid Sudoku solver using bitmask constraint propagation with forward checking and MRV backtracking.

![make.fun Build](https://img.shields.io/badge/make.fun-build-brightgreen?logo=makefun&logoColor=white)
![make.fun Test](https://img.shields.io/badge/make.fun-test-blue?logo=makefun&logoColor=white)
![make.fun Deploy](https://img.shields.io/badge/make.fun-deploy-purple?logo=makefun&logoColor=white)

## Usage

```bash
python main.py
```

The solver reads 64 Sudoku grids from stdin (one per line, 81 characters each) and outputs the solved grids.