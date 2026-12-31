Modulo a prime `p`, dividing by `b` means multiplying by the number `x` with `b · x ≡ 1`. Compute
`a / b` modulo `p` for `t` pairs.

### Input
The first line has `t` and the prime `p` (1 ≤ t ≤ 10^4, 2 ≤ p ≤ 10^9 + 7). Each of the next `t`
lines has `a` and `b` (0 ≤ a < p, 1 ≤ b < p).

### Output
One line with the result from 0 to `p - 1` for each pair.

> Fermat's little theorem says `b^(p-1) ≡ 1`. So `b^(p-2)` is the number you need.
