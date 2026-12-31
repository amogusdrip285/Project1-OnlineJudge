Each town in a tree with root 1 has 0 coins at the start. Handle `q` orders: `1 a b v` gives `v`
coins to every town on the way from `a` to `b`; `2 x` asks for all coins in the region below `x`,
including `x`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 5 · 10^4). Each of the next `n - 1` lines has two
connected towns. Each of the next `q` lines has one order (1 ≤ v ≤ 10^6). There is at least one
question.

### Output
One line with the answer to each question.

> In the heavy-light order, every subtree is one range as well, if you always visit the heavy child
> first. So you need one structure with range add and range sum. There is also a shorter way with
> differences on the tree.
