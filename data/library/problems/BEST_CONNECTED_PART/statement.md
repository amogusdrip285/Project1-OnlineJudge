The beds of a garden are connected like a tree. Each bed has a value, which can be negative. Choose
a connected part of the garden (at least one bed) with the largest total value.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the values of the beds, from -10^9 to
10^9. Each of the next `n - 1` lines has a path between two beds.

### Output
The largest total value.

> What is the best connected part whose highest node is `x`? A child joins only if its own best part
> is positive.
