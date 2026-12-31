In how many ways can you pick three positions `i < j < k` such that the three numbers there add up to `s`?

### Input
The first line has `n` and `s` (3 ≤ n ≤ 2000, |s| ≤ 10^9). The second line has `n` different integers with
absolute value at most 10^9.

### Output
The number of ways.

> Sort the numbers and fix the smallest one. The other two can be found with one pointer from the left and one
> from the right.
