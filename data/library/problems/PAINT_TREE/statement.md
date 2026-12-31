Paint each node of a tree black or white so that the black nodes form one connected area with at least one
node. For each node `x`: in how many ways is this possible if `x` must be black?

### Input
The first line has `n` and `m` (1 ≤ n ≤ 10^5, 2 ≤ m ≤ 10^9). Each of the next `n - 1` lines has a branch
between two nodes.

### Output
`n` lines with the answers for the nodes 1 to `n`, modulo `m`.

> `m` doesn't have to be prime, so you can't divide. Use products of the neighbours before and after each
> child.
