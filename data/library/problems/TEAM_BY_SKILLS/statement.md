A project needs `k` skills. Each of `n` people has some of them and asks for a certain pay. What is
the cheapest team that has all skills together?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 100, 1 ≤ k ≤ 12). Each of the next `n` lines has the pay (1
to 10^9) and a word of `k` digits: digit `i` is `1` if the person has skill `i`.

### Output
The smallest total pay, or `-1` if no team has all skills.

> `cost[set]` is the cheapest way to have at least the skills in `set`. Each person improves some of
> these values.
