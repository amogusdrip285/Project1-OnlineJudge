You have `n` ropes and need `k` pieces of the same whole length. Pieces are cut from the ropes; two ropes
can't be joined. How long can the pieces be?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 10^5, 1 ≤ k ≤ 10^9). The second line has the lengths of the ropes,
from 1 to 10^9.

### Output
The largest possible length, or 0 if even length 1 does not give enough pieces.

> For a fixed length it is easy to count the pieces. If a length works, all shorter ones work too.
