Everyone in a country belongs to one of two camps, but nobody says which. You hear `q` messages: either two
people are in the same camp, or they are in different camps. A message that contradicts the earlier accepted
messages is a lie and is ignored. Which messages are lies?

### Input
The first line has `n` and `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). Each of the next `q` lines has `t`, `a` and `b`
(a ≠ b): `t = 1` means that `a` and `b` are in the same camp, `t = 2` means different camps.

### Output
For each message, `OK` if it is accepted or `LIE` if it is a lie.

> Use two copies of each person, one for each camp. A message always joins two pairs of copies.
