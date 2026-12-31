A list starts with `n` zeros. Each of `q` operations adds a number `x` to every position from `l` to
`r`. Print the list after all operations.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 50000). Each of the next `q` lines has `l`, `r` and `x`
(1 ≤ l ≤ r ≤ n, -10^6 ≤ x ≤ 10^6).

### Output
The `n` final values on one line.

> Store only where the value changes: `+x` at `l` and `-x` just after `r`.
