`n` towns are connected by `n - 1` roads of different lengths. A race must run over different towns
and have the length `k` exactly. What is the smallest number of roads for such a race?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 10^5, 1 ≤ k ≤ 10^6). Each of the next `n - 1` lines has two
towns and the length of the road between them (0 to 10^6).

### Output
The smallest number of roads, or `-1` if there is no such race.

> Look at all races through the centroid. For each length up to `k`, store the fewest roads needed to
> get so far from the centroid. Compare each part with the parts before it.
