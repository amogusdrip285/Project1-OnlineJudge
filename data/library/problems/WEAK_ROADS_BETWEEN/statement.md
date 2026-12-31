A road is critical for a trip from `a` to `b` if every route from `a` to `b` uses it. For `q` trips:
how many roads are critical?

### Input
The first line has `n`, `m` and `q` (2 ≤ n ≤ 10^5, 1 ≤ m, q ≤ 10^5). Each of the next `m` lines has
a road between two different towns. The network is connected. Each of the next `q` lines has a trip
`a b`.

### Output
One line with the number of critical roads for each trip.

> Only bridges can be critical. In the DFS tree, count the bridges from the root to each town, and use
> the lowest common ancestor.
