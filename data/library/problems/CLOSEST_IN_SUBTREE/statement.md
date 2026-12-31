Each node of a tree with root 1 has a number. For every node, find the smallest difference between
the numbers of two different nodes in the part below it, including the node itself.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the numbers of the nodes, from 0 to 10^9.
The third line has the parents of the nodes 2 to `n`.

### Output
One line with `n` numbers; `-1` for nodes with nothing below them.

> Each node keeps a sorted set of all numbers below it. Always insert the smaller set into the larger
> one, and compare each new number with its two neighbours.
