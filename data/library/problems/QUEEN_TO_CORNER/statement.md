A queen stands on a large board, `x` columns and `y` rows away from the lower left corner. Two
players move her in turns, any number of squares to the left, downwards, or diagonally to the lower
left. Whoever puts her into the corner wins. Who wins if both play perfectly?

### Input
The first line has `t` (1 ≤ t ≤ 1000). Each of the next `t` lines has `x` and `y` (0 ≤ x, y ≤ 1000,
not both 0).

### Output
One line with `FIRST` or `SECOND` for each game.

> Going through all moves of all squares is slow. For each square, remember whether there is already a
> losing square in its row, its column or its diagonal.
