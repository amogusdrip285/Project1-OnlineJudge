Choose any of `n` stones so that their total weight is as close as possible to `t`. How large is the
difference?

### Input
The first line has `n` and `t` (1 ≤ n ≤ 36, 0 ≤ t ≤ 10^12). The second line has `n` weights from 1
to 10^10.

### Output
The smallest possible difference between the total weight and `t`. Choosing no stone is allowed.

> Compute all sums of the first half and sort them. For each sum of the second half, look for the best
> partner with binary search.
