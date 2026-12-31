For every range of exactly `k` neighbouring numbers, take the largest minus the smallest number.
What is the sum of all these differences?

### Input
The first line has `n` and `k` (1 ≤ k ≤ n ≤ 10^5). The second line has `n` integers from 0 to 10^9.

### Output
The sum of the differences.

> Run the sliding window twice, once for the maximum and once for the minimum.
