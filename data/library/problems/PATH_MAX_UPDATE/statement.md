Every node of a tree has a value. Carry out two kinds of operations:

- `1 v x`: change the value of node `v` to `x`;
- `2 a b`: print the largest value on the path from `a` to `b`, both ends included.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 50000). The second line has `n` values. Each of the next `n - 1`
lines has two nodes joined by an edge. Each of the last `q` lines has one operation. Values are integers
from 1 to 10^9. There is at least one operation of the second kind.

### Output
The answer of each operation of the second kind, one per line.

> Cut the tree into paths so that every way to the root crosses only a few of them.
