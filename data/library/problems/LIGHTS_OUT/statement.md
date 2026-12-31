A board has `n` rows and `m` columns of lamps that are also buttons. Pressing a lamp switches it and
its neighbours above, below, left and right. In how many ways can you choose a set of lamps to press
so that all lights go out?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 20). Each of the next `n` lines has `m` digits: `1` for a
lamp that is on, `0` for one that is off.

### Output
The number of sets modulo 1000000007 (0 if it is impossible).

> Each lamp gives one equation modulo 2. Solve the system with Gaussian elimination, with whole rows
> as bit sets. Every free variable doubles the number of solutions.
