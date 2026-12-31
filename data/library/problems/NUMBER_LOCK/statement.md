A lock has four wheels with the digits 0 to 9. One move turns one wheel by one step, up or down; 0
and 9 are neighbours. Some combinations are blocked: if the lock shows one of them, it jams. What is
the smallest number of moves from the start to the goal without a blocked combination on the way?

### Input
The first line has the start and the goal, four digits each. The second line has `k` (0 ≤ k ≤ 9000).
The third line has the `k` blocked combinations; the start and the goal are not among them.

### Output
The smallest number of moves, or `-1` if it is impossible.

> There are only 10000 combinations, and each has 8 neighbours.
