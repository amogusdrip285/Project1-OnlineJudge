Everyone in a company except employee 1 has one direct boss. For each question `a b`: is `a` a boss of `b`,
directly or through other people?

### Input
The first line has `n` and `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). The second line has `n - 1` numbers: the direct
bosses of employees 2, 3, …, n. Each of the next `q` lines has `a` and `b` (a ≠ b).

### Output
`YES` or `NO` for each question.

> Walk through the tree depth-first and note when you enter and when you leave each person.
