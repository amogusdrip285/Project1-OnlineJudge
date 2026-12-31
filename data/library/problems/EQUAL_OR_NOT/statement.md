Somebody tells you facts about `n` unknown numbers, one after the other: `a = b` means that numbers
`a` and `b` are equal, `a ! b` means that they are different. Which is the first fact that
contradicts the facts before it?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 10^5). Each of the next `m` lines has a fact in the form
`a = b` or `a ! b`, where `a` and `b` are from 1 to `n`.

### Output
The number of the first fact (1 to `m`) that contradicts the ones before it, or `OK` if all can be
true.

> Guess how many of the first facts are fine. For a fixed number of facts, handle all `=` facts first
> and then check all `!` facts.
