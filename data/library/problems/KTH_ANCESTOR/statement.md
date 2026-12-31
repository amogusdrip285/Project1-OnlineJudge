In a company, everyone except employee 1 has one direct boss. The 1st boss of a person is their direct boss,
the 2nd boss is the boss of that boss, and so on. Answer `q` questions: who is the `k`-th boss of `x`?

### Input
The first line has `n` and `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). The second line has `n - 1` numbers: the direct
bosses of employees 2, 3, …, n. Each of the next `q` lines has `x` and `k` (1 ≤ x, k ≤ n).

### Output
One line for each question: the number of the boss, or `-1` if there is none.

> Prepare the 1st, 2nd, 4th, 8th, … boss of everyone.
