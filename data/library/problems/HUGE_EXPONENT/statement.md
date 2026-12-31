Compute `a^b` modulo `m`, where `b` has up to 10^5 digits.

### Input
The first line has `a` and `m` (0 ≤ a ≤ 10^9, 1 ≤ m ≤ 10^9). The second line has the number `b` (b ≥
1) without leading zeros.

### Output
The remainder.

> If you know `a^12`, then `a^123 = (a^12)^10 · a^3`. So you can read `b` digit by digit.
