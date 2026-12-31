Two-way roads connect `n` cities. A round trip starts and ends in the same city and uses every road at most
once. Is there a round trip with at least one road?

### Input
The first line has `n` and `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Each of the next `m` lines has a road between
two different cities. There is at most one road between two cities. Not all cities have to be connected.

### Output
`YES` or `NO`.

> Search from every city that you haven't visited yet. A road to a visited city that you didn't come from
> closes a cycle.
