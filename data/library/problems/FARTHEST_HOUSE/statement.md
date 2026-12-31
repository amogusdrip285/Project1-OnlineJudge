`n` houses are connected by `n - 1` paths, so there is one route between any two houses. For each house, how
many paths away is the house that is farthest from it?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n - 1` lines has a path between two houses.

### Output
One line with `n` numbers, for the houses 1 to `n`.

> First compute the deepest place below each house. Then pass down the best route that goes up and away.
