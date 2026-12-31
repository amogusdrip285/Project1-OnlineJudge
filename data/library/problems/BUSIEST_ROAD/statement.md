`n` towns are connected by `n - 1` roads. `m` trucks each drive along the only route between two
towns. How many trucks use each road?

### Input
The first line has `n` and `m` (2 ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Each of the next `n - 1` lines has the
two towns of a road. Each of the next `m` lines has the start and the goal of a truck.

### Output
One line with `n - 1` numbers: the trucks on each road, in the order of the input.

> This is a difference array on a tree: +1 at the start and at the goal, -2 at their lowest common
> ancestor. Then add up from the leaves to the root.
