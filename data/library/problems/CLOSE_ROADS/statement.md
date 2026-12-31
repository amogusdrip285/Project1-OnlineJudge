Two-way roads connect `n` places. A thief wants to get from place 1 to place `n`. The police can close any
road. How many roads must be closed, at least, so that the thief can't get there?

### Input
The first line has `n` and `m` (2 ≤ n ≤ 500, 1 ≤ m ≤ 2000). Each of the next `m` lines has a road between
two different places. There can be several roads between two places.

### Output
The smallest number of roads.

> This is the minimum cut, and it equals the number of routes from 1 to `n` that share no road.
