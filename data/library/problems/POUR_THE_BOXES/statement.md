`n` boxes stand in a row; box `i` holds one ball of the colour `c_i`. Handle `q` orders `a b` (a ≠
b): pour everything from box `a` into box `b`. After each order, tell how many different colours are
now in box `b`.

### Input
The first line has `n` and `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). The second line has the colours `c_i`
from 1 to 10^9. Each of the next `q` lines has one order.

### Output
One line for each order with the number of different colours in box `b`.

> It doesn't matter which box you really empty. Move the balls from the smaller set, and swap the
> names of the boxes if necessary.
