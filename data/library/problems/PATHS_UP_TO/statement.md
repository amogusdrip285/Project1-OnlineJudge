In a tree, every edge has a length. How many pairs of nodes have a distance of at most `k`?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 5 · 10^4, 0 ≤ k ≤ 10^9). Each of the next `n - 1` lines has
two connected nodes and the length of the edge (1 to 10^4).

### Output
The number of pairs of different nodes.

> Take the centroid and sort the distances of all nodes to it. Two pointers count the pairs with a
> small sum. Subtract the pairs that lie in the same part, and go on with each part.
