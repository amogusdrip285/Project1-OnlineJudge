`n` people numbered 1 to `n` stand in a circle. Counting starts at person 1, and every `k`-th person
leaves the circle; the counting goes on with the next person still standing. Who is the last one left?

With `n = 7` and `k = 3`, people leave in the order 3, 6, 2, 7, 5, 1, so person 4 is left.

### Input
One line with `n` and `k` (1 ≤ n ≤ 10^6, 1 ≤ k ≤ 10^9).

### Output
The number of the last person.

> When one person has left, the rest is the same problem with `n - 1` people and shifted numbers.
