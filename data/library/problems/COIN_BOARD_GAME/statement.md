A token stands in the upper left cell of a board of numbers. Two players take turns to move it one cell to
the right or down, and the player who moves gets the number of the new cell. The numbers can be negative.
The game ends in the lower right cell. Each player wants their own points minus the other's to be as large
as possible. What is this difference for the first player?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 500). Each of the next `n` lines has `m` integers with absolute
value at most 10^6.

### Output
The points of the first player minus those of the second.

> Let `f` be the best difference for the player who moves from a cell. How does `f` follow from the cells to
> the right and below?
