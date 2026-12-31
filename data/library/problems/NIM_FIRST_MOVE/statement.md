In Nim, two players take turns to take one or more stones from one heap. Whoever takes the last stone wins.
How many different first moves guarantee that the first player wins? Moves are different if they use another
heap or another number of stones.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the sizes of the heaps, from 1 to 10^9.

### Output
The number of winning first moves.

> A position is lost for the player who moves if the XOR of all heaps is 0. How large must a heap become to
> make the XOR 0?
