In a binary tree every node has at most a left and a right child. The preorder walk visits a node, then its
left part, then its right part. The inorder walk visits the left part, then the node, then the right part.
From these two walks, find the postorder walk: left part, right part, node.

### Input
The first line has `n` (1 ≤ n ≤ 2000). The second line has the preorder walk and the third line the inorder
walk. Nodes have the numbers 1 to `n`.

### Output
The postorder walk.

> The first node of the preorder walk is the root. Where is it in the inorder walk?
