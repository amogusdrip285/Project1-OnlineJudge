`n` workers do `n` jobs, one job each. You know the pay of each worker for each job. What is the
smallest total pay?

### Input
The first line has `n` (1 ≤ n ≤ 200). Each of the next `n` lines has the `n` pays of a worker, from
0 to 10^9.

### Output
The smallest total pay.

> There are too many workers for a table over all sets. The Hungarian algorithm adds one worker after
> the other and keeps "discounts" for rows and columns so that all chosen pairs cost exactly 0.
