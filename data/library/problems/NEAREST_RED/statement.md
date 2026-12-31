The nodes of a tree are blue, except node 1, which is red. Two kinds of events happen: `1 x` paints node `x`
red, and `2 x` asks how many branches it is from `x` to the nearest red node.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). Each of the next `n - 1` lines has a branch between two
nodes. Each of the next `q` lines has an event.

### Output
One line with the answer for each event of kind 2.

> In a centroid decomposition, every node lies in at most 17 parts. For each centroid, keep the distance to
> the nearest red node of its part.
