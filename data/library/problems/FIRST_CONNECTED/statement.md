At first there are no roads between `n` towns. Then `m` roads are built, one after another. Answer many
questions: after how many roads could you travel between towns `a` and `b` for the first time?

### Input
The first line has `n`, `m` and `q` (1 ≤ n, m, q ≤ 50000). Each of the next `m` lines has the two towns joined by
a road, in the order they are built. Each of the last `q` lines has `a` and `b`.

### Output
For each question, the number of roads, 0 if `a` and `b` are the same town, or -1 if they are never
connected.

> A binary search for one question means building all roads about 16 times. All questions can share those
> 16 rounds.
