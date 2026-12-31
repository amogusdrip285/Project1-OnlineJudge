Keep a list and carry out two kinds of operations:

- `1 l r x`: add `x` to every number from position `l` to position `r`;
- `2 l r`: print the sum of the numbers from position `l` to position `r`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 50000). The second line has `n` integers. Each of the next `q`
lines has one operation (1 ≤ l ≤ r ≤ n). All values have absolute value at most 10^6. There is at least
one operation of the second kind.

### Output
The answer of each operation of the second kind, one per line.

> A segment tree can leave a note at a node ("add `x` to everything below") and pass it on only when it
> has to go deeper. Two Fenwick trees also work.
