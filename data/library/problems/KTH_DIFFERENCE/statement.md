Take every pair of numbers from a list and write down the difference (larger minus smaller). Which
is the `k`-th smallest of these differences?

### Input
The first line has `n` and `k` (2 ≤ n ≤ 10^5, 1 ≤ k ≤ n · (n - 1) / 2). The second line has `n`
integers from 0 to 10^9.

### Output
The `k`-th smallest difference.

> Guess a difference `d` and count the pairs with a difference of at most `d`. In the sorted list, two
> pointers do that in one pass.
