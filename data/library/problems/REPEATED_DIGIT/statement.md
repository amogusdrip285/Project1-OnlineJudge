Write the digit `d` exactly `n` times in a row, for example `777…7`. What is the remainder of this
number modulo `m`?

### Input
One line with `d`, `n` and `m` (1 ≤ d ≤ 9, 1 ≤ n ≤ 10^18, 1 ≤ m ≤ 10^9).

### Output
The remainder.

> You cannot always divide by 9 modulo `m`. Instead, build the row of length `2k` from two rows of
> length `k`: `x · 10^k + x`.
