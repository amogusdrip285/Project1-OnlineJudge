A park has one-way paths between `n` places. A place is safe if every walk that starts there must
end at some point, because it reaches a place without a way out. Find all safe places.

### Input
The first line has `n` and `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Each of the next `m` lines has a path
from `a` to `b`.

### Output
The number of safe places in the first line, and the safe places in growing order in the second line
(empty if there are none).

> Places without a way out are safe. Go backwards: a place becomes safe when all its paths lead to
> safe places.
