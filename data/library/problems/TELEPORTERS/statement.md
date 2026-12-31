Each of `n` planets has one teleporter that always leads to the same planet. For each question: where are
you if you start on planet `x` and use `k` teleporters?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has `n` numbers: the planets to which the
teleporters of planets 1 to `n` lead. Each of the next `q` lines has `x` and `k` (1 ≤ x ≤ n, 0 ≤ k ≤ 10^9).

### Output
One line with the planet for each question.

> From the targets after 1 step you get those after 2 steps, then after 4, 8, 16, … steps.
