A list of `n` zeros is changed `m` times. A change `l r x` adds `x` at position `l`, `2x` at
position `l + 1`, `3x` at position `l + 2`, and so on up to position `r`. What does the list look
like in the end?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 10^5). Each of the next `m` lines has `l`, `r` and `x` (1
≤ l ≤ r ≤ n, 1 ≤ x ≤ 1000).

### Output
The final list in one line.

> Apply the idea of a difference array twice: the differences between neighbours are themselves
> constant on a range.
