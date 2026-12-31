A castle is a tree of rooms with the entrance 1. A guide enters a room, then visits all rooms below
it one after the other, always the smallest number first, and comes back. Answer `q` questions:
which room is the `k`-th new room that is entered, if the tour begins in room `x` and only covers
the part below it?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has the parents of the rooms 2 to
`n`. Each of the next `q` lines has `x` and `k` (1 ≤ x, k ≤ n).

### Output
One line per question: the room, or `-1` if the tour has fewer than `k` rooms. Room `x` is the first
one.

> Write down the order of the whole tour once. The tour from `x` is a block of this list that starts
> at `x`.
