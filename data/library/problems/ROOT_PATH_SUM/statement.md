Water flows from a spring (node 1) down a tree of pipes. Handle `q` orders: `1 x v` adds `v` litres
to node `x`; `2 x` asks how much was added in total to the nodes on the way from the spring to `x`,
both included. At the start, nothing has been added.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has the parents of the nodes 2 to
`n`. Each of the next `q` lines has one order (1 ≤ v ≤ 10^9). There is at least one question.

### Output
One line with the answer to each question.

> Adding to node `x` changes the answer for exactly the nodes in its subtree. In the Euler tour, that
> is one range.
