You may take exactly `k` of `n` courses. Course `i` gives `c_i` points. Many courses need another
course first; you can only take them if you also take that one. What is the largest number of
points?

### Input
The first line has `n` and `k` (1 ≤ k ≤ n ≤ 2000). Line `i` of the next `n` lines has the course
that course `i` needs (0 if it needs none) and its points `c_i` (1 ≤ c_i ≤ 10^6). No course needs
itself, directly or through others.

### Output
The largest number of points.

> `best[x][j]` is the best result with `j` courses from the subtree of `x`, including `x`. Join the
> children one after the other. If you only go up to the sizes of the subtrees, everything together
> takes `n²` steps.
