You can drive between all `n` towns, but some roads are critical: if one of them is closed, the
network falls apart. How many new roads must be built at least so that no road is critical any more?

### Input
The first line has `n` and `m` (2 ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Each of the next `m` lines has a road
between two different towns; there may be several roads between the same towns. The network is
connected.

### Output
The smallest number of new roads.

> Shrink each region without critical roads to one point. A tree is left. Each of its leaves needs a
> new road, and one road serves two leaves.
