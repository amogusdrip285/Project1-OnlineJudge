A robot walks from the top left to the bottom right cell of a grid and only moves right or down. Some
cells are blocked. How many different paths are there?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 500). Each of the next `n` lines has `m` characters: `.` is
free, `*` is blocked.

### Output
The number of paths, modulo 10^9 + 7. If the first or the last cell is blocked, the answer is 0.
