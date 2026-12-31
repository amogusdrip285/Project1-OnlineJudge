Find the shortest route from town 1 to town `n` and print it. If there are several shortest routes,
choose the one with the fewest roads; if there are still several, take the first one in alphabetical
order (compare the first different town).

### Input
The first line has `n` and `m` (2 ≤ n ≤ 1000, 0 ≤ m ≤ 10^4). Each of the next `m` lines has `a`, `b`
and the length `w` (1 ≤ w ≤ 10^6) of a road that can be used in both directions.

### Output
The first line has the length of the route, the second line its towns. Print `-1` if there is no
route.

> Compute the distances from town `n` instead of town 1. Then walk from town 1, always to the smallest
> neighbour that is still on a best route.
