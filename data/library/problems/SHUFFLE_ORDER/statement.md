A machine always shuffles `n` cards in the same way: the card at position `i` moves to position `p[i]`.
After how many shuffles are all cards back in their first positions?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has `p[1], …, p[n]`, a permutation of 1 to `n`.

### Output
The smallest positive number of shuffles, modulo 10^9 + 7.

> The cards move in cycles. The answer is the least common multiple of the cycle lengths; it can be huge, so
> work with prime factors.
