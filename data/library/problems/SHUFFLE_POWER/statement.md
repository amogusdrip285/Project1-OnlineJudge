A machine always shuffles `n` cards in the same way: the card at position `i` moves to position `p[i]`.
Where is each card after `k` shuffles?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 10^5, 0 ≤ k ≤ 10^18). The second line has `p[1], …, p[n]`, a
permutation of 1 to `n`.

### Output
`n` numbers: the positions of the cards that started at positions 1, 2, …, n.

> Each card moves in a cycle. In a cycle of length `c`, only `k mod c` matters.
