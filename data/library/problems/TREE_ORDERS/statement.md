Every node of a binary tree has up to two children, a left one and a right one. There are three
classic ways to write down all nodes: node – left – right (preorder), left – node – right (inorder),
and left – right – node (postorder). Print all three.

### Input
The first line has `n` (1 ≤ n ≤ 5000). Line `i` of the next `n` lines has the left and the right
child of node `i`, or 0 if there is no such child. The root is node 1.

### Output
Three lines: preorder, inorder and postorder.

> One recursive function visits the left part, then the right part. The three orders differ only in
> when you write down the node.
