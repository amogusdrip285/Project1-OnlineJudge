A cook can put `m` ingredients on a pizza. Each of `n` guests has two wishes, for example "with
ingredient 3" or "without ingredient 5". Is there a pizza on which every guest gets at least one
wish?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 10^5). Each of the next `n` lines has two wishes. A wish
is a sign `+` (with) or `-` (without) and the number of an ingredient, separated by a space.

### Output
`YES` or `NO`.

> If a guest doesn't get the first wish, then the second one must come true, and the other way round.
> Draw these arrows. It is impossible exactly if "with x" and "without x" can reach each other for
> some `x`.
