Employee 1 is the director; everyone else has one direct boss. A department is a person together with
everyone below them. Carry out two kinds of operations:

- `1 v x`: change the salary of `v` to `x`;
- `2 v`: print the total salary of the department of `v`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 50000). The second line has `n` salaries. Each of the next
`n - 1` lines has `a` and `b`: `a` is the direct boss of `b`. Each of the last `q` lines has one
operation. Salaries are integers from 0 to 10^9. There is at least one operation of the second kind.

### Output
The answer of each operation of the second kind, one per line.

> Number the people in the order of a depth-first walk. Each department then is one block of numbers.
