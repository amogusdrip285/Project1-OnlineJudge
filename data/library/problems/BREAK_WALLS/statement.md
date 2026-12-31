Go from the top left to the bottom right cell of a maze, one step up, down, left or right at a time.
You may break walls to get through. How many walls must you break at least? The number of steps doesn't
matter.

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 400). Each of the next `n` lines has `m` characters: `.` is
free, `#` is a wall. The first and last cells are free.

### Output
The smallest number of walls to break.

> Moving costs 0 or 1. With such costs a double-ended queue replaces the heap of Dijkstra's algorithm.
