A company has `n` employees. Employee 1 is the director; everyone else has exactly one direct boss, and
everybody is below the director. For each employee, count the people below them, directly or not.

### Input
The first line has `n` (1 ≤ n ≤ 50000). The second line has `n - 1` integers: the boss of employees
2, 3, …, `n`. When `n = 1` this line is empty.

### Output
`n` numbers on one line: how many people are below each employee.

> A boss can have a larger number than the people below them. The tree can also be a chain of 50000
> people, which is too deep for recursion in Python.
