In a family, everyone except person 1 has one known parent. The `k`-th ancestor of a person is the parent (k
= 1), the grandparent (k = 2), and so on. For each question `x k`: how many other people have the same
`k`-th ancestor as `x`?

### Input
The first line has `n` and `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). The second line has `n - 1` numbers: the
parents of persons 2, 3, …, n. Each of the next `q` lines has `x` and `k` (1 ≤ x, k ≤ n).

### Output
One line for each question. If `x` has no `k`-th ancestor, the answer is 0.

> Find the ancestor first. Then count the people below it who are as deep as `x`: in a depth-first order they
> are neighbours among all people of that depth.
