Find the smallest number `x ≥ 0` for which `x · x` and `a` have the same remainder modulo the prime
`p`.

### Input
The first line has `t` (1 ≤ t ≤ 1000). Each of the next `t` lines has `a` and the prime `p` (2 ≤ p ≤
10^9 + 7, 0 ≤ a < p).

### Output
One line per question with `x`, or `-1` if there is no such number.

> `a^((p-1)/2)` tells whether a root exists. If `p` leaves the remainder 3 modulo 4, a single power
> gives the root. Otherwise use the algorithm of Tonelli and Shanks or that of Cipolla. The second
> root is `p - x`.
