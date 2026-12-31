You can choose from `n` jobs. Job `i` goes from day `a` to day `b`, both included, and pays `p`. You
can only do one job at a time. How much can you earn at most?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n` lines has `a`, `b` and `p` (1 ≤ a ≤ b ≤
10^9, 1 ≤ p ≤ 10^9).

### Output
The largest income.

> Sort the jobs by their last day. Either you skip a job, or you take it together with the best income
> from jobs that end before it starts.
