Conway's Game of Life is played on a board of cells that are alive (`#`) or dead (`.`). In every step, all
cells change at the same moment. A living cell stays alive if 2 or 3 of its eight neighbours are alive. A
dead cell becomes alive if exactly 3 neighbours are alive. All other cells are dead. Cells outside the board
are always dead. Show the board after `k` steps.

### Input
The first line has `n`, `m` and `k` (1 ≤ n, m ≤ 50, 0 ≤ k ≤ 100). Each of the next `n` lines has `m`
characters.

### Output
The board after `k` steps.
