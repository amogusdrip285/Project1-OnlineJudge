Some of `n` villages have a shop. For every village, how many roads is it to the nearest shop?

### Input
The first line has `n`, `m` and `k` (1 ≤ k ≤ n ≤ 50000, 0 ≤ m ≤ 50000). The second line has `k` different
villages with a shop. Each of the next `m` lines has two villages joined by a road, which works in both
directions.

### Output
`n` numbers on one line: for each village the number of roads to the nearest shop, or -1 if no shop can
be reached.

> Searching from each village is too slow. Start one search from all shops at once.
