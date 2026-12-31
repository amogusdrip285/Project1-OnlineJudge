How many integers from 1 to `k` have a digit sum that is a multiple of `d`? The number `k` can have
thousands of digits.

### Input
The first line has `k` (1 ≤ k < 10^3000), the second line has `d` (1 ≤ d ≤ 100).

### Output
The count modulo 1000000007.

> Read `k` from the left. For each remainder of the digit sum, count the beginnings that are already
> smaller than that of `k`; one more beginning is equal to it.
