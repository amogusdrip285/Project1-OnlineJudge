A village is a tree of houses connected by paths. A guard in a house watches that house and all houses that
are directly connected to it. How many guards are needed to watch every house?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n - 1` lines has a path between two houses.

### Output
The smallest number of guards.

> Go from the leaves to the root. If a house is not watched by any house below it, the best place for the
> guard is its parent.
