The results of a competition come in one after the other. After each result, print the `k`-th
highest score so far. Equal scores count separately.

### Input
The first line has `n` and `k` (1 ≤ k ≤ n ≤ 10^5). The second line has `n` scores from 0 to 10^9.

### Output
One line with `n` numbers. As long as there are fewer than `k` results, print `-1`.

> Keep only the `k` best scores in a heap whose top is the smallest of them.
