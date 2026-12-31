A hand on a round clock with the hours 0 to `m - 1` starts at 0 and jumps `a` hours forward in each
step. After how many steps does it point to hour `b` for the first time?

### Input
The first line has `t` (1 ≤ t ≤ 10^4). Each of the next `t` lines has `a`, `b` and `m` (1 ≤ m ≤
10^18, 0 ≤ a, b < m).

### Output
One line per question: the smallest number of steps `x ≥ 0`, or `-1` if it never happens.

> You need `a · x ≡ b` modulo `m`. If `g = gcd(a, m)` doesn't divide `b`, it is impossible. Otherwise
> divide everything by `g` and use the inverse of `a`.
