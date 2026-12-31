Compute `a^b mod m`, the remainder when `a` to the power `b` is divided by `m`.

### Input
The first line has `t` (1 ≤ t ≤ 5000). Each of the next `t` lines has `a`, `b` and `m`
(0 ≤ a ≤ 10^9, 0 ≤ b ≤ 10^18, 1 ≤ m ≤ 10^9). Take `0^0` as 1.

### Output
For each line, the value of `a^b mod m`.

> `a^b` is the square of `a^(b/2)` when `b` is even, so about 60 steps are enough.
