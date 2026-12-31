`n` towns are connected by `n - 1` one-way roads (without the arrows, it would be a tree). From the
capital, you must be able to reach every town. Choose the capital so that as few roads as possible
must be turned around.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n - 1` lines has `a` and `b`: a road from
`a` to `b`.

### Output
The smallest number of roads in the first line, and all towns that are possible capitals with this
number in the second line, in growing order.

> Count the roads to turn for town 1. If the capital moves over one road to a neighbour, only this
> road changes.
