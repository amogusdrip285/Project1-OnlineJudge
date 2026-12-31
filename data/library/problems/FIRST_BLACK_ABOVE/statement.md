All nodes of a tree with root 1 are white. Handle `q` orders: `1 x` changes the colour of node `x`
from white to black or back; `2 x` asks for the first black node on the way from the root to `x`,
both included.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). Each of the next `n - 1` lines has two connected
nodes. Each of the next `q` lines has one order. There is at least one question.

### Output
One line with the node for each question, or `-1` if there is no black node on the way.

> Split the tree into heavy chains and keep the black nodes of each chain in a set. A way to the root
> crosses only a few chains; the answer lies in the highest one with a black node on the way.
