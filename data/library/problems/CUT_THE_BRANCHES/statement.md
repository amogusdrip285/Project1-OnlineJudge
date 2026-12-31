Two players take turns to cut a tree with root 1. Each player chooses an edge and cuts it; the part
that is no longer connected to the root falls down and is out of the game. Whoever cannot cut any
more loses. Who wins if both play perfectly?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the parents of the nodes 2 to `n`.

### Output
`FIRST` or `SECOND`. If `FIRST`, print in a second line how many different first cuts win.

> The value of a node is the XOR of `value + 1` over all its children. To count the winning cuts, go
> down from the root and ask which value each part should have so that the total becomes 0.
