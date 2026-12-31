`n` chess players have different strengths. At the start everybody is in their own club. Handle `q`
orders: `1 a b` joins the clubs of `a` and `b` (nothing happens if it is the same club); `2 a k`
asks for the player with the `k`-th largest strength in the club of `a`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has the strengths: the numbers 1
to `n` in any order. Each of the next `q` lines has one order (1 ≤ a, b ≤ n, 1 ≤ k ≤ 10). There is
at least one question.

### Output
One line for each question: the number of the player, or `-1` if the club has fewer than `k`
members.

> Keep the members of each club in a sorted set. When two clubs join, move the members of the smaller
> one.
