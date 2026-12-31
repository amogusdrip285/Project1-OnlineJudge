`n` trees must be cut down to the ground. Each second a saw shortens one tree by 1 metre, and then
it must be charged. Charging costs `b_i`, where `i` is the largest number of a tree that is already
completely cut down. Before the first cut, the saw is charged for free. The heights grow:
`1 = a_1 < a_2 < …`, and the charging costs fall: `b_1 > b_2 > … > b_n = 0`. What is the smallest
total cost?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the heights `a_i`, the third line the
costs `b_i`. All numbers are at most 10^9.

### Output
The smallest total cost.

> When the last tree is down, everything else is free. Let `cost[i]` be the price for bringing down
> tree `i` right after tree `j`: `cost[j] + b_j · a_i`. For each `j`, that is a line in `a_i`.
