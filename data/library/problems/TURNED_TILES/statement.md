A square tile is divided into `n` × `n` small fields, and each field is painted in one of `c`
colours. Two tiles are the same if you can turn one of them so that it looks like the other. How
many different tiles are there?

### Input
One line with `n` and `c` (1 ≤ n ≤ 10^9, 1 ≤ c ≤ 10^9).

### Output
The number of different tiles modulo 1000000007.

> Burnside's lemma: for each of the four turns, count the paintings that it doesn't change, and take
> the average.
