Cut a list of `n` numbers into exactly `k` parts of neighbouring numbers. In each part, count the
pairs of equal numbers. What is the smallest possible total of these counts?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 2 · 10^4, 1 ≤ k ≤ 20, k ≤ n). The second line has `n`
integers from 1 to `n`.

### Output
The smallest total.

> When the end of the last part moves right, its best start never moves left. So solve the middle end
> first, then both halves (divide and conquer). The cost of a range can be kept up to date with two
> moving pointers.
