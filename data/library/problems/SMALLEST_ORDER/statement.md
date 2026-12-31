`n` pupils give a talk one after the other. For some pairs, pupil `a` must speak before pupil `b`.
Among all orders that are allowed, find the first one in alphabetical order (compare the first
different number).

### Input
The first line has `n` and `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Each of the next `m` lines has `a` and
`b`: `a` speaks before `b`.

### Output
The order in one line, or `-1` if no order is allowed.

> Among all pupils who may speak now, always take the smallest number. A heap finds it quickly.
