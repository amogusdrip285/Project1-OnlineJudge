One-way flights connect `n` cities. Flight `i` costs `w` coins; if `w` is negative, you earn coins. Is there
a round trip on which you earn more than you pay, so that you can repeat it forever?

### Input
The first line has `n` and `m` (1 ≤ n ≤ 1000, 1 ≤ m ≤ 5000). Each of the next `m` lines has `a`, `b` and
`w`: a flight from `a` to `b` (|w| ≤ 10^9). A flight can start and end in the same city.

### Output
`YES` or `NO`.

> Bellman-Ford: start with distance 0 everywhere and relax all flights `n` times. What does it mean if the
> last round still improves something?
