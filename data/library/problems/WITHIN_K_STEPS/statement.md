A network of `n` people is a tree. A message from person `x` reaches everybody who is at most `k`
steps away, including `x`. How many people does the message of each person reach?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 10^5, 0 ≤ k ≤ 20). Each of the next `n - 1` lines has two
people who know each other.

### Output
`n` lines: the number of people that a message from person 1, 2, …, `n` reaches.

> Count for each node how many nodes below it have the distance 0, 1, …, `k`. Then add those above it:
> take the values of the parent, and subtract what came from the node itself.
