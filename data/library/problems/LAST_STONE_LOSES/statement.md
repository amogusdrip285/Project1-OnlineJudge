Two players take turns. There are `n` stones, and each move removes 1, 3 or 4 of them. Whoever takes
the last stone loses. Both play perfectly. Who wins?

### Input
The first line has `t` (1 ≤ t ≤ 1000). Each of the next `t` lines has an integer `n` (1 ≤ n ≤ 10^5).

### Output
One line with `FIRST` or `SECOND` for each game.

> A position is good if at least one move leads to a position that is bad for the other player. Nobody
> left to move after the last stone was taken: whoever is to move then has won.
