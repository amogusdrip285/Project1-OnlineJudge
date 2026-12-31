Every node of a tree has a value, at first 0. Two kinds of events happen: `1 a b v` adds `v` to all nodes on
the path from `a` to `b` (both ends included), and `2 a b` asks for the sum of the values on the path from
`a` to `b`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). Each of the next `n - 1` lines has a branch between two
nodes. Each of the next `q` lines has an event (1 ≤ v ≤ 10^6).

### Output
One line with the answer for each event of kind 2.

> Heavy-light decomposition cuts every path into few ranges. For each range you need "add to a range" and "sum
> of a range".
