Answer many questions about the shortest route between two towns. Roads work in both directions.

### Input
The first line has `n`, `m` and `q` (1 ≤ n ≤ 120, 0 ≤ m ≤ 10^4, 1 ≤ q ≤ 10^4). Each of the next `m` lines
has `a`, `b` and `c`: a road between `a` and `b` of length `c` (1 ≤ c ≤ 10^9). There can be several roads
between two towns. Each of the last `q` lines has two towns `x` and `y`.

### Output
For each question, the length of the shortest route from `x` to `y`, or -1 if there is none.
