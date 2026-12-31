One-way roads with lengths connect `n` cities. How long is the shortest route from city 1 to city `n`, and
how many different routes have this length?

### Input
The first line has `n` and `m` (2 ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Each of the next `m` lines has `a`, `b` and
`w`: a one-way road from `a` to `b` of length `w` (1 ≤ w ≤ 10^9). There can be several roads between two
cities; they give different routes.

### Output
The shortest length and the number of routes modulo 10^9 + 7, or `-1` if there is no route.

> Extend Dijkstra's algorithm: together with each distance, keep the number of ways to reach it.
