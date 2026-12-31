Given `n` numbers, choose some of them (or none) and xor them all together. How many different results are there,
and which of the asked numbers can be a result?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 50000). The second line has `n` integers and the third line `q` integers,
all from 0 to 10^18.

### Output
On the first line, the number of different results. Then for each of the `q` numbers `YES` if it can be a result,
otherwise `NO`.

> This is Gaussian elimination where every number is a row of 60 bits.
