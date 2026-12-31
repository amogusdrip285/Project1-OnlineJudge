Handle `n` orders in a coordinate system: `1 l r k b` draws the piece of the line `y = k · x + b`
from `x = l` to `x = r`; `2 x` asks for the largest `y` of all pieces drawn so far at the place `x`.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n` lines has one order. All `l`, `r` and
`x` are from 0 to 10^5 (l ≤ r), all `k` are from -10^6 to 10^6, and all `b` are from -10^12 to
10^12. There is at least one question.

### Output
One line for each question with the largest `y`, or `NONE` if no piece covers this place.

> A Li Chao tree keeps one line per node: the one that wins in the middle. The loser can only win in
> one of the two halves. A short piece first falls into a few nodes, as in a normal segment tree.
