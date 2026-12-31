Find the smallest `x ≥ 0` such that `a^x` has the remainder `b` when divided by the prime number `p`.

### Input
The first line has `t` (1 ≤ t ≤ 50). Each of the next `t` lines has `a`, `b` and `p` (2 ≤ p ≤ 10^9 + 7, `p`
is prime, 1 ≤ a, b < p).

### Output
One line with `x` for each case, or `-1` if there is none.

> Write `x = i·s - j` with `s` close to the square root of `p`. Then `a^(i·s) = b·a^j`: compute one side for
> all `j` and look up the other one.
