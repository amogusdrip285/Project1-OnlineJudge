Two players take turns to take stones from a heap. The allowed numbers of stones are given; a player who
can't move loses. Both play as well as possible. For each heap size, who wins: the first or the second
player?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 10^5, 1 ≤ k ≤ 50). The second line has the `k` different allowed
numbers, from 1 to `n`.

### Output
One word with `n` letters. Letter `i` is `W` if the first player wins with `i` stones, or `L` if they lose.

> A heap is winning if some move leads to a heap that is losing for the other player.
