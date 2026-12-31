Each house in a tree-shaped village has a colour. Handle `q` orders: `1 x c` paints house `x` in
colour `c`; `2 a b` asks how many blocks of colour you see on the way from `a` to `b`. Neighbouring
houses of the same colour belong to one block.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 5 · 10^4). The second line has the colours of the houses.
Each of the next `n - 1` lines has two houses connected by a path. Each of the next `q` lines has
one order. All colours are from 1 to 10^9. There is at least one question.

### Output
One line with the answer to each question.

> The number of blocks is 1 plus the number of colour changes. Give each node (except the root) a 1 if
> its colour differs from its parent. But a repainted house has many children: count only the change
> to the heavy child in the tree, and compare the light edges directly.
