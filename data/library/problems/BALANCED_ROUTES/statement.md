Every node of a tree is black or white. How many routes between two different nodes contain equally
many black and white nodes (both ends included)?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has a word of `n` letters: `B` if the node is
black, `W` if it is white. Each of the next `n - 1` lines has two connected nodes.

### Output
The number of routes. The route from `a` to `b` and the one from `b` to `a` count only once.

> Black is +1 and white is -1. For the routes through the centroid, count how many nodes of each part
> have each sum.
