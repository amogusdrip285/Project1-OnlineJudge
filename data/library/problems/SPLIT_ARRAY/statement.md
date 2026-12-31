Cut a list of `n` positive numbers into `k` blocks of neighbouring numbers. A block costs the square of its sum.
Find the smallest total cost.

### Input
The first line has `n` and `k` (1 ≤ k ≤ n ≤ 3000, k ≤ 200). The second line has `n` integers from 1 to 10^5.

### Output
The smallest total cost.

> Trying every last block is too slow. If you know where the best last cut is for one length, where can it be
> for a longer one?
