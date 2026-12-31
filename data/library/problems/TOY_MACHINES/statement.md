A factory has `n` machines. Machine `i` makes one toy every `k_i` seconds, and all machines work at
the same time. How long does it take until `t` toys are finished?

### Input
The first line has `n` and `t` (1 ≤ n ≤ 10^5, 1 ≤ t ≤ 10^9). The second line has the times `k_i`
from 1 to 10^9.

### Output
The smallest number of seconds.

> In `s` seconds, machine `i` makes `s / k_i` toys. Stop adding when you have enough, so that the sum
> doesn't overflow.
