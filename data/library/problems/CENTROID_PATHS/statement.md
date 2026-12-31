In a tree with `n` nodes, how many pairs of nodes are exactly `k` edges apart?

### Input
The first line has `n` and `k` (1 ≤ k ≤ n ≤ 50000). Each of the next `n - 1` lines has two nodes joined by an
edge.

### Output
The number of pairs. A pair counts once, not once for each direction.

> Take a node that splits the tree into parts of at most half the size. Count the pairs whose way goes
> through it, remove it, and repeat for every part.
