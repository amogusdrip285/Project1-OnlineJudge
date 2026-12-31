Every node of a tree has a value, which can be negative. Find the path with the largest sum of values. A
path has at least one node and visits no node twice.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the `n` values, with absolute value at most 10^9.
Each of the next `n - 1` lines has a branch between two nodes.

### Output
The largest sum.

> For each node, compute the best path that starts there and goes down. The best path overall turns at some
> node and uses at most two such paths.
