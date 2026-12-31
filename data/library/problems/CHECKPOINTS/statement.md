A city has `n` crossings with one-way streets. A police car at crossing `i` also protects crossing
`j` if it can drive from `i` to `j` and back again. A post at crossing `i` costs `c_i`. What does it
cost at least to protect the whole city, and in how many ways can the posts be chosen for this price
with as few posts as possible?

### Input
The first line has `n` and `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). The second line has the costs `c_i`
from 0 to 10^9. Each of the next `m` lines has a street from `a` to `b`.

### Output
The smallest cost, and the number of ways modulo 1000000007.

> Each strongly connected group needs exactly one post. Take the cheapest place in each group and
> count how many places have this price.
