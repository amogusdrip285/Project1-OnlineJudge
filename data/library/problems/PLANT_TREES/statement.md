A garden has `n` places in a row. A tree at place `i` brings the profit `a_i` (which may be
negative). Two trees may never stand next to each other. Plant exactly `k` trees. What is the
largest profit?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 10^5, 1 ≤ k ≤ (n + 1) / 2). The second line has the profits
`a_i` from -10^9 to 10^9.

### Output
The largest profit.

> Each further tree brings less extra profit than the one before. So let every tree cost a fee and
> drop the rule "exactly `k`". Search for the fee for which the best plan has `k` trees.
