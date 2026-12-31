A hiker crosses a mountain area, a table of heights, from the upper left to the lower right field,
moving up, down, left or right. The difficulty of a route is the largest height difference between
two fields that follow each other. What is the smallest possible difficulty?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 300). Each of the next `n` lines has `m` heights from 0
to 10^9.

### Output
The smallest difficulty.

> Dijkstra's algorithm also works if the length of a route is not the sum but the maximum of its
> steps.
