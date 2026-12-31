In a tree with root 1, a node without children is a leaf. The height is the number of edges on the
longest way from the root down to a leaf. Find the number of leaves and the height.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the parents of the nodes 2 to `n`.

### Output
The number of leaves and the height of the tree.

> The parent of a node can have a larger number than the node. So walk down from the root instead of
> going through the nodes in order.
