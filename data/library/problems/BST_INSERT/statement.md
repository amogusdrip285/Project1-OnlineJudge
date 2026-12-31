In a binary search tree, all smaller numbers are on the left of a node and all larger numbers on its
right. `n` different numbers are put into an empty tree one after the other: each one walks down
from the root and takes the first free place. For each number, print its parent.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has `n` different integers from 1 to 10^9.

### Output
One line with the parent of each number, in the order of the input. The first number has parent 0.

> Walking down can take very long if the tree is one long chain. The parent is always one of the two
> numbers next to the new one in sorted order: the one that came later.
