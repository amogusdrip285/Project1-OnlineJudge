You make a necklace with `n` beads and have beads of `k` colours. Two necklaces are the same if one becomes the
other by turning it; flipping it over is not allowed. How many different necklaces are there?

### Input
One line with `n` and `k` (1 ≤ n ≤ 10^6, 1 ≤ k ≤ 10^9).

### Output
The number of necklaces, modulo 10^9 + 7.

> Burnside's lemma: take the average, over all turns, of the number of patterns that the turn doesn't change.
