You have the marks of `n` tests. What is the longest run of tests in a row whose average is at least
`k`?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 10^5, 0 ≤ k ≤ 10^9). The second line has `n` marks from 0 to
10^9.

### Output
The length of the longest run, or 0.

> Subtract `k` from every mark. Then you need the longest range whose sum is not negative.
