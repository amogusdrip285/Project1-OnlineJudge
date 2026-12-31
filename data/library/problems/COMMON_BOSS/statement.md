In a company, everybody except the head (person 1) has exactly one boss. For `q` pairs of people:
who is the lowest person that is above both? A person counts as above themselves.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has the bosses of the people 2 to
`n`. Each of the next `q` lines has two people `a` and `b`.

### Output
One line for each pair: the number of the common boss, and how many levels below the head this
person is.

> Bring both to the same level. Then let both jump up together, as far as they stay different, in
> steps of powers of two.
