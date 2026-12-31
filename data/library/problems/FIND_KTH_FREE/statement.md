A row has `n` free chairs. Handle `q` orders: `1 k` gives the `k`-th free chair (from the left) to a
guest; `2 x` frees chair `x` again if it is taken. For each guest, which chair do they get?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). Each of the next `q` lines has one order (1 ≤ k, x
≤ n). The first order is of kind 1.

### Output
One line for each order of kind 1: the number of the chair, or `-1` if there are fewer than `k` free
chairs.

> Store the number of free chairs in a segment tree. At each node you see whether the `k`-th one lies
> in the left or in the right half.
