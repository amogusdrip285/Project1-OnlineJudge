A bracelet has `n` beads, each in one of `c` colours. A bracelet can be turned around the wrist and
also flipped over; it stays the same bracelet. How many different bracelets are there?

### Input
The first line has `t` (1 ≤ t ≤ 100). Each of the next `t` lines has `n` and `c` (1 ≤ n ≤ 10^6, 1 ≤
c ≤ 10^9).

### Output
One line with the number of bracelets modulo 1000000007 for each question.

> For the turns, a turn by `i` beads leaves `c^gcd(i, n)` patterns unchanged. For the flips, look at
> the axis: it goes through beads or between them. Divide by `2n` at the end.
