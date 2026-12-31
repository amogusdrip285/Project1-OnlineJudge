You do `n` tasks one after the other. Task `i` takes `t_i` days and should be ready by day `d_i`.
For each day a task is late, you pay `c_i`. What is the smallest total fine?

### Input
The first line has `n` (1 ≤ n ≤ 18). Each of the next `n` lines has `t_i`, `d_i` and `c_i` (1 ≤ t_i,
d_i, c_i ≤ 10^4).

### Output
The smallest total fine.

> If you know which tasks are done, you also know which day it is, whatever the order was. So a set of
> tasks is enough as a state.
