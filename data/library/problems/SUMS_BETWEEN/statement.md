How many ranges of neighbouring numbers have a sum from `a` to `b`?

### Input
The first line has `n`, `a` and `b` (1 ≤ n ≤ 10^5, -10^14 ≤ a ≤ b ≤ 10^14). The second line has `n` integers
with absolute value at most 10^9.

### Output
The number of ranges.

> Use merge sort on the prefix sums. When both halves are sorted, two pointers count the pairs between them.
