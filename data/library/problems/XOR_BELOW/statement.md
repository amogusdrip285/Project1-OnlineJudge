How many pairs of positions `i < j` in a list have `a_i XOR a_j < k`?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 10^5, 0 ≤ k ≤ 10^9). The second line has `n` integers from 0
to 10^9.

### Output
The number of pairs.

> Store the numbers of the left side in a binary trie with counts. Follow the bits of `a_j XOR k` from
> the top; whenever the bit of `k` is 1, a whole branch counts.
