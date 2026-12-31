Put the shortest possible fence around `n` trees. Print the trees that are corners of the fence. A tree that
lies on a straight side of the fence is not a corner.

### Input
The first line has `n` (3 ≤ n ≤ 50000). Each of the next `n` lines has the integer coordinates `x` and `y` of a
tree, with absolute value at most 10^9. All trees are at different places, and they are not all on one
line.

### Output
On the first line, the number of corners. Then the corners, one per line, counterclockwise. Start with the
corner that has the smallest `x`, and among those the smallest `y`.
