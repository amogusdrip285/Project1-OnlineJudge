You have as many coins of the values `a` and `b` as you like. Find `x` and `y`, both not negative, with
`a·x + b·y = c`.

### Input
The first line has `t` (1 ≤ t ≤ 10^5). Each of the next `t` lines has `a`, `b` and `c` (1 ≤ a, b ≤ 10^9, 0 ≤
c ≤ 10^18).

### Output
For each case, `x` and `y` with the smallest possible `x`, or `-1` if there is no solution.

> The extended Euclidean algorithm finds one solution. All others differ by multiples of `b / gcd(a, b)` in
> `x`. Reduce before you multiply.
