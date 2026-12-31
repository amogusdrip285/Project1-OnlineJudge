`n` villages are connected by `n - 1` roads. For `q` questions `a b c`: does the route from `a` to
`b` pass through village `c`? If not, how far is `c` from the route?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). Each of the next `n - 1` lines has a road between
two villages. Each of the next `q` lines has `a`, `b` and `c`.

### Output
One line per question: the number of roads from `c` to the nearest village of the route (0 if `c` is
on it).

> Going from `a` to `c` and on to `b` uses the route once and the way to `c` twice.
