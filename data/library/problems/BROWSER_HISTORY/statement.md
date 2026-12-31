A browser starts on the page `home`. `visit x` opens the page `x` and forgets everything that lay
ahead. `back` goes one page back and `forward` one page ahead; if there is no such page, nothing
happens. Which page is shown after each step?

### Input
The first line has `q` (1 ≤ q ≤ 10^5). Each of the next `q` lines has `visit x`, `back` or
`forward`. The name `x` has at most 10 small letters.

### Output
One line with the shown page after each step.

> Two stacks are enough: the pages behind you and the pages ahead of you.
