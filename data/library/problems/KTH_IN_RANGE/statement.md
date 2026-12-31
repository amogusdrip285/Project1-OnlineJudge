For each question `l r k`: which number is in place `k` if you sort the numbers at the positions `l` to `r`?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 50000). The second line has `n` integers with absolute value at
most 10^9. Each of the next `q` lines has `l`, `r` and `k` (1 ≤ l ≤ r ≤ n, 1 ≤ k ≤ r - l + 1).

### Output
One line with the number for each question.

> Binary search the answer for all questions at the same time. In each round, add the numbers in sorted order
> to a Fenwick tree and check every question at its middle.
