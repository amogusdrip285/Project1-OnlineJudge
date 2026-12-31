`n` trampolines stand in a row. From trampoline `i` you fly `a_i` places to the right. Handle `q`
orders: `1 i x` sets `a_i` to `x`; `2 i` asks how many jumps you make, starting on trampoline `i`,
until you leave the row.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 5 · 10^4). The second line has the numbers `a_i`. Each of
the next `q` lines has one order. All `a_i` and `x` are from 1 to `n`. There is at least one
question.

### Output
One line with the answer to each question.

> Cut the row into blocks of about `√n` places. For each place, store how many jumps lead out of the
> block and where you land. A change only affects its own block.
