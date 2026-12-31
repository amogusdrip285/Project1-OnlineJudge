A plan shows a tree of `n` stations. You build one station first; after that, each new station must
be a neighbour of a station that is already built. In how many orders can you build all stations if
you begin with station 1? And with station 2, …, `n`?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n - 1` lines has two neighbouring stations.

### Output
`n` lines: the number of orders modulo 1000000007 when station 1, 2, …, `n` is built first.

> For a fixed first station, the answer is `n!` divided by the sizes of all subtrees. If the start
> moves to a neighbour, only two sizes change.
