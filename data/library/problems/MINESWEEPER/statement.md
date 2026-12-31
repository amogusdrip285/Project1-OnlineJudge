In the game Minesweeper, each free square shows how many of its up to 8 neighbours (also diagonal
ones) hide a mine. Fill in the numbers.

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 300). Then come `n` lines with `m` characters each: `*`
for a mine and `.` for a free square.

### Output
The same board, with every `.` replaced by its number.

> Go through the differences -1, 0 and 1 with two small loops, and check that you stay on the board.
