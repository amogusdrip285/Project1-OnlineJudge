Compute `a · b` modulo `m`. The numbers are so large that the product doesn't fit into 64 bits.

### Input
The first line has `t` (1 ≤ t ≤ 10^4). Each of the next `t` lines has `a`, `b` and `m` (0 ≤ a, b ≤
10^18, 1 ≤ m ≤ 10^18).

### Output
One line with the remainder for each line.

> Do it like fast powers, but with doubling instead of squaring: `a · b` is twice `a · (b / 2)`, plus
> `a` if `b` is odd.
