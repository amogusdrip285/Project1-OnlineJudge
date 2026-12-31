Each node of a tree with root 1 has a lamp. Handle `q` orders: `1 x` switches all lamps below `x`,
including `x` (on becomes off, off becomes on); `2 x` asks how many lamps below `x`, including `x`,
are on.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has the parents of the nodes 2 to
`n`. The third line has a word of `n` digits: `1` if the lamp of the node is on at the start, `0` if
it is off. Each of the next `q` lines has one order. There is at least one question.

### Output
One line with the answer to each question.

> Switching a range turns the number of lit lamps `c` into `size - c`. A segment tree with a mark
> "still to be switched" does it.
