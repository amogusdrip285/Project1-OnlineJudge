One-way flights connect `n` cities. How many new one-way flights are needed, at least, so that you can get
from every city to every other city?

### Input
The first line has `n` and `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Each of the next `m` lines has a flight from
`a` to `b`.

### Output
The smallest number of new flights.

> Replace each strongly connected component by one node. Count the nodes that no flight reaches and those that
> no flight leaves.
