Everyone in a company except employee 1 has one direct boss. A team is a person together with everyone below
them. Two kinds of events happen: `1 x v` gives `v` coins to everyone in the team of `x`, and `2 x` asks how
many coins `x` has. At first everyone has 0 coins.

### Input
The first line has `n` and `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). The second line has `n - 1` numbers: the direct
bosses of employees 2, 3, …, n. Each of the next `q` lines has an event (1 ≤ v ≤ 10^9).

### Output
One line with the answer for each event of kind 2.

> In a depth-first order, every team is a range of neighbouring people. Adding to a range and asking for one
> place is easy with a Fenwick tree.
