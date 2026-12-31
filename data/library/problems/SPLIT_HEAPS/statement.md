Two players take turns. A move splits one heap of stones into two heaps of different sizes, both with at
least one stone. The player who can't move loses. Both play as well as possible. Who wins?

### Input
The first line has `t` (1 ≤ t ≤ 100). Each game has two lines: the number of heaps `n` (1 ≤ n ≤ 1000) and
their sizes (1 to 2000).

### Output
`FIRST` or `SECOND` for each game.

> The heaps are independent games. Compute the Grundy number of each heap size: the smallest number that is
> not among the XOR values of its possible splits.
