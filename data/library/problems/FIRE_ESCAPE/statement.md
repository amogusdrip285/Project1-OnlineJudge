A house has walls (`#`), free cells (`.`), burning cells (`F`) and you (`A`). Every minute you move to a
neighbouring free cell, and then the fire spreads to all neighbouring cells that are not walls. You must
never be in a burning cell, not even right after the fire has spread. You are safe as soon as you step out
of the house from a cell on its border. How fast can you get out?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 1000). Each of the next `n` lines has `m` characters with exactly
one `A`.

### Output
The smallest number of minutes, including the last step out of the house, or `-1` if you can't escape.

> First compute when the fire reaches each cell, starting from all burning cells at the same time.
