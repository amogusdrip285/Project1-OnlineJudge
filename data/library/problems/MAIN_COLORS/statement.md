Every node of a tree with root 1 has a colour. For each node, look at the part of the tree that consists of
the node and everything below it. Add up all colours (as numbers) that occur most often there; if several
occur equally often, add all of them.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the colours of the nodes, from 1 to `n`. Each of
the next `n - 1` lines has a branch between two nodes.

### Output
One line with `n` sums, for the nodes 1 to `n`.

> Keep the colour counts of each part in a map. When joining two maps, always put the smaller one into the
> larger one.
