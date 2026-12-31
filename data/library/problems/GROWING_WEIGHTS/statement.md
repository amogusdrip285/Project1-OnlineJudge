Choose a range of neighbouring numbers in a list. Its value is 1 times the first number plus 2 times
the second plus 3 times the third, and so on. What is the largest possible value? The range may be
empty; then the value is 0.

### Input
The first line has `n` (1 ≤ n ≤ 2 · 10^5). The second line has `n` integers from -10^7 to 10^7.

### Output
The largest value.

> With the prefix sums `P` of `a_i` and `Q` of `i · a_i`, the range after `l` up to `r` has the value
> `Q_r - Q_l - l · (P_r - P_l)`. For each `l`, this is a line in `P_r`.
