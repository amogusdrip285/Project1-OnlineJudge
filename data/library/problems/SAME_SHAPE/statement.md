Two trees with root 1 have the same shape if you can rename and reorder the nodes of one tree so
that it becomes the other. The root stays the root. For each pair of trees, do they have the same
shape?

### Input
The first line has the number of pairs `t` (1 ≤ t ≤ 1000). Each pair has three lines: the number of
nodes `n` (2 ≤ n ≤ 10^5), then the parents of the nodes 2 to `n` in the first tree, then those in
the second tree. All `n` together are at most 10^5.

### Output
One line with `YES` or `NO` for each pair.

> Give every subtree a number, so that equal shapes get equal numbers. The shape of a node is the
> sorted list of the numbers of its children.
